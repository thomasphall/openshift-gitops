import sys, yaml
expected = {"virt-east": "true", "virt-west": "true", "control": None}
for obj in yaml.safe_load_all(sys.stdin):
    meta = obj["metadata"]
    name, labels = meta["name"], meta["labels"]
    flag = labels.get("acm/cnv-operator-install")
    if flag != expected.pop(name) or labels.get("owner") != "lab":
        raise ValueError("Unexpected labels on " + name)
    print(f"{name:12} owner=lab   opt-in={flag or 'absent'}")
if expected:
    raise ValueError("Missing clusters")
print("PASS  Two selected clusters, one unchanged control")
