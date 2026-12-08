# Lab image

Option A: devcontainer (VS Code or GitHub Codespaces): fde-day-labs ships `.devcontainer/devcontainer.json`,
which installs Python, Docker-in-Docker, pandoc, Tesseract with the Bengali model and the requirements, then runs the tests.

Option B: offline VM or USB bundle for low-bandwidth venues:
1. `pip download -r requirements.txt -d wheels/` and `pip install --no-index --find-links wheels -r requirements.txt`
2. `ollama pull gpt-oss:20b && ollama pull bge-m3`, then copy `~/.ollama/models` to the bundle
3. `docker save` the pinned images into `images.tar`; load with `docker load -i images.tar`
4. Include both repos as Git bundles: `git bundle create fde-day-labs.bundle --all`
