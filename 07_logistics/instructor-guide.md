# Instructor guide for the course day

- **Ratio**: one teaching assistant per eight learners; one floating TA for infrastructure.
- **Before the day**: send the diagnostic two weeks ahead; run bootcamp; confirm every laptop passes
  `make offline` 48 hours before; share the lab image or devcontainer.
- **Model access**: one shared vLLM server per 10–12 learners on a GPU with enough memory for the
  reviewer model, plus Ollama on laptops that can run gpt-oss-20b. Fallback: `FDE_FAKE_LLM=1` so nobody is blocked.
- **Network**: pre-pull models and images onto a local registry or USB drives; do not rely on venue Wi-Fi.
- **Timing**: if a lab overruns by 10 minutes, move its stretch goal to homework, never cut the checkpoint.
- **Checkpoints**: learners paste the evidence string from `make cpN` into the course page; TAs spot-check.
- **Capstone**: the instructor, not peers, gives the final score.
- **After the day**: export the cohort's stacks (backup JSON) and start weeks 1–4 the following Monday.
