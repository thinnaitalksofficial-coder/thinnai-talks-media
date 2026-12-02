"""Prepare a Kaggle dataset folder and kernel folder for one clip batch.

Usage: python tools/kaggle_prepare.py jobs/<batch>
The batch folder holds:
  prompts.csv      shot,prompt,negative,seconds (same columns the notebook already reads)
  shots/           shotNN.png images
  batch.json       {"only_shots": [..], "kernel_slug": "thinnai-<batch>"}  (only_shots optional)
Writes build/dataset (Kaggle dataset) and build/kernel (notebook + kernel-metadata.json).
"""
import json, os, re, shutil, sys

batch_dir = sys.argv[1].rstrip("/")
user = os.environ["KAGGLE_USERNAME"]
cfg = json.load(open(os.path.join(batch_dir, "batch.json")))
name = os.path.basename(batch_dir).lower().replace("_", "-")
ds_slug = f"thinnai-{name}-shots"
kernel_slug = cfg.get("kernel_slug", f"thinnai-{name}-clips")

# dataset
ds = "build/dataset"
shutil.rmtree("build", ignore_errors=True)
os.makedirs(ds)
shutil.copy(os.path.join(batch_dir, "prompts.csv"), ds)
shutil.copytree(os.path.join(batch_dir, "shots"), os.path.join(ds, "shots"))
json.dump({"title": ds_slug, "id": f"{user}/{ds_slug}", "licenses": [{"name": "CC0-1.0"}]},
          open(os.path.join(ds, "dataset-metadata.json"), "w"))

# kernel
kd = "build/kernel"
os.makedirs(kd)
nb = json.load(open("tools/wan22_template.ipynb"))
only = cfg.get("only_shots", [])
for c in nb["cells"]:
    src = "".join(c["source"])
    if src.startswith("ONLY_SHOTS"):
        src = re.sub(r"^ONLY_SHOTS = .*$", f"ONLY_SHOTS = {only}   # batch {name}", src, count=1, flags=re.M)
        c["source"] = src
nb_name = "clips.ipynb"
json.dump(nb, open(os.path.join(kd, nb_name), "w"))
json.dump({
    "id": f"{user}/{kernel_slug}",
    "title": kernel_slug,
    "code_file": nb_name,
    "language": "python",
    "kernel_type": "notebook",
    "is_private": True,
    "enable_gpu": True,
    "enable_internet": True,
    "machine_shape": "NvidiaTeslaT4",
    "dataset_sources": [f"{user}/{ds_slug}"],
}, open(os.path.join(kd, "kernel-metadata.json"), "w"), indent=1)

with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a") as f:
    f.write(f"dataset={user}/{ds_slug}\nkernel={user}/{kernel_slug}\n")
print("dataset", ds_slug, "kernel", kernel_slug, "shots", only or "all")
