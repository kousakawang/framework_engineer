"""Framework Engineer Phase 1 target config.

Copy this file to your GPU/SGLang environment, edit values, then run:

    python -m framework_engineer.cli validate-config --config /path/to/config.py
    python -m framework_engineer.cli run-phase1 --config /path/to/config.py
"""

# Group-level metadata.
task_group_id = "linear_attention_targets_h20"
output_root = "/tmp/linear_attention_targets"

target_model = "unknown"
target_framework = "SGLang"
target_hardware = "unknown"
objective = "Generate snapshot task packs for framework-owned target interfaces."

# Required shared service/workload controls.
service_cmd = """
python -m sglang.launch_server \
  --model-path /path/to/model \
  --host 127.0.0.1 \
  --port 30000
""".strip()

workload_cmd = """
python /path/to/run_workload.py \
  --endpoint http://127.0.0.1:30000
""".strip()

# Required shared forward boundary.
forward_boundary_file = "/path/to/sglang/python/sglang/srt/models/model_file.py"
forward_boundary_line = 123

# Optional service controls.
non_cudagraph_service_cmd = None
health_url = "http://127.0.0.1:30000/health"
startup_timeout = 240
workload_timeout = 1200
extra_env = {
    # "CUDA_VISIBLE_DEVICES": "0",
    # "PYTHONPATH": "/path/to/sglang/python",
}

# Optional capture/selection controls.
signature = "candidate(*args, **kwargs)"
max_capture_groups = 64
max_samples_per_group = 8
max_samples_per_forward_per_group = 3
max_selected_groups = 8
max_selected_samples_per_group = 8

# Optional validation controls.
run_baseline = True
run_probe_env = False
skip_env_check = True
run_benchmark_smoke = False
validate_device = "cuda"
validate_warmup = 3
validate_repeat = 5
force = False

# Multi-target recommended form. Each target becomes one independent task_pack.
targets = [
    {
        "task_id": "target_1",
        "target_file": "/path/to/target_file.py",
        "target_line": 100,
        "drop_first_arg": False,
    },
    {
        "task_id": "target_2",
        "target_file": "/path/to/target_file.py",
        "target_line": 200,
        "drop_first_arg": False,
    },
]

# Single-target compatibility form. Use this instead of `targets` if desired:
#
# task_id = "single_target"
# task_pack = "/tmp/single_target_task_pack"
# target_file = "/path/to/target_file.py"
# target_line = 100
# drop_first_arg = False
