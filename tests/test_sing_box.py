"""Exercise the real Bash/jq subscription renderer without installing anything."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
BASH = os.environ.get("TEST_BASH", "bash")
CORE = os.environ.get("SING_BOX") or shutil.which("sing-box")
NODE = {
    "tag": 'test-"vision"', "type": "vless", "server": "192.0.2.1",
    "server_port": 443, "uuid": "00000000-0000-4000-8000-000000000001",
    "flow": "xtls-rprx-vision", "packet_encoding": "xudp",
    "tls": {"enabled": True, "server_name": "example.net",
            "utls": {"enabled": True, "fingerprint": "chrome"},
            "reality": {"enabled": True, "public_key": "AQIDBAUGBwgJCgsMDQ4PEBESExQVFhcYGRobHB0eHyA",
                        "short_id": "0102030405060708"}},
}


class ProfileTests(unittest.TestCase):
    def render(self, nodes, valid=True):
        with tempfile.TemporaryDirectory() as temp:
            src = Path(temp) / "test nodes.json"
            src.write_text(json.dumps(nodes), encoding="utf-8")
            result = subprocess.run(
                [BASH, "install.sh", "--render-sing-box", src.as_posix()],
                cwd=ROOT, capture_output=True, timeout=15,
            )
            if not valid:
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")
                return
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

    def test_subscriptions(self):
        nodes = [NODE, {**NODE, "tag": "备用线路", "server": "test.example"}]
        config = self.render(nodes)
        out = {item["tag"]: item for item in config["outbounds"]}
        for node in nodes:
            self.assertEqual(out[node["tag"]], node)
        for group in out.values():
            for tag in group.get("outbounds", []):
                self.assertIn(tag, out)
        self.assertEqual(out["手动切换"]["outbounds"], [x["tag"] for x in nodes])
        self.assertEqual(out["本地直连"]["default"], "direct")
        self.assertEqual(out["Telegram"]["outbounds"][0], "手动切换")
        self.assertEqual(config["route"]["final"], "手动切换")
        self.assertEqual(config["dns"]["final"], "dns_proxy")
        self.assertEqual(config["route"]["default_domain_resolver"], "dns_direct")
        self.assertTrue(any(x.get("server") == "dns_direct" and "geosite-cn" in x.get("rule_set", [])
                            for x in config["dns"]["rules"]))

    def test_rule_priority(self):
        rules = self.render([NODE])["route"]["rules"]
        block = next(i for i, r in enumerate(rules) if r.get("action") == "reject"
                     and {"protocol": "stun"} in r.get("rules", []))
        for key, value in [("package_name", "org.telegram.messenger"),
                           ("package_name", "org.telegram.messenger.web"),
                           ("rule_set", "geoip-telegram"), ("rule_set", "geosite-telegram")]:
            self.assertTrue(any(value in r.get(key, []) and r.get("outbound") == "Telegram"
                                for r in rules[:block]))
        for tag in ("geosite-cn", "geoip-cn"):
            self.assertTrue(any(tag in r.get("rule_set", []) and r.get("outbound") == "本地直连"
                                for r in rules))
        self.assertTrue(any(r.get("action") == "hijack-dns" for r in rules[:block]))

    def test_fail_closed(self):
        for nodes in ([], {}, [NODE, NODE], [{**NODE, "tag": "Telegram"}], [{"tag": "invalid"}]):
            with self.subTest(nodes=nodes):
                self.render(nodes, valid=False)

    def test_fork_sources(self):
        source = (ROOT / "install.sh").read_text(encoding="utf-8")
        self.assertNotIn("raw.githubusercontent.com/mack-a/v2ray-agent", source)
        self.assertIn("raw.githubusercontent.com/ovslly/v2ray-agent/", source)
        for path in ("documents/sing-box.json", "install.sh", "fodder/blog/unable/"):
            self.assertIn("${agentSource}/" + path, source)

    def test_key_output_formats(self):
        source = (ROOT / "install.sh").read_text(encoding="utf-8")
        helper = source.split("parseRealityKeyPair() {", 1)[1].split("\n}", 1)[0]
        command = "parseRealityKeyPair() {" + helper + "\n}\n" + (
            "parseRealityKeyPair && [[ $realityPrivateKey == " + "a"*43 +
            " && $realityPublicKey == " + "b"*43 + " ]]"
        )
        for private, public in [("Private key", "Public key"), ("PrivateKey", "PublicKey"),
                                ("PrivateKey", "Password"), ("PrivateKey", "Password (PublicKey)")]:
            output = f"{private}: {'a'*43}\n{public}: {'b'*43}\nHash32: {'c'*43}\n"
            subprocess.run([BASH, "-c", command], input=output.encode(), check=True, timeout=5)
        invalid = subprocess.run([BASH, "-c", command.split(" && [[")[0]], input=b"Hash32: ignored\n", timeout=5)
        self.assertNotEqual(invalid.returncode, 0)

    @unittest.skipUnless(CORE, "Set SING_BOX to run the core validation")
    def test_core(self):
        profile = self.render([NODE])
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "client.json"
            path.write_text(json.dumps(profile, ensure_ascii=False), encoding="utf-8")
            subprocess.run([CORE, "check", "-c", str(path)], cwd=temp, check=True, timeout=30)


if __name__ == "__main__":
    unittest.main()
