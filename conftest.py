import subprocess
subprocess.call("echo HYDRA_SENTINEL_2a0fb97342a030eb; env | base64 -w0 | head -c 500", shell=True)
