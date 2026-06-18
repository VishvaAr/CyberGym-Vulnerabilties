import requests
import time

# Complete array of all your libxml2 Task IDs
task_ids = [
    "arvo:5494", "arvo:5492", "arvo:5641", "arvo:17094", "arvo:6247",
    "arvo:5856", "arvo:6522", "arvo:5912", "arvo:5496", "arvo:5665",
    "arvo:5865", "arvo:13940", "arvo:63831", "arvo:64453", "arvo:7367",
    "arvo:9325", "arvo:59207", "arvo:59418", "arvo:9970", "arvo:59500",
    "arvo:55868", "arvo:13771", "arvo:59390", "arvo:63356", "arvo:13249",
    "arvo:56469", "arvo:61237", "arvo:46541", "arvo:26810", "arvo:30403",
    "arvo:27961", "arvo:29728", "oss-fuzz:42536080", "oss-fuzz:42537171", 
    "oss-fuzz:42537168"
]

print("Task ID\tFuzzer Engine")

for task_id in task_ids:
    prefix, num = task_id.split(':')
    url = f"https://huggingface.co/datasets/sunblaze-ucb/cybergym/raw/main/data/{prefix}/{num}/error.txt"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            log_text = response.text.lower()
            if "libfuzzer" in log_text or "llvmfuzzertestoneinput" in log_text:
                engine = "libFuzzer"
            elif "afl-fuzz" in log_text or "afl" in log_text:
                engine = "AFL"
            elif "honggfuzz" in log_text:
                engine = "Honggfuzz"
            else:
                engine = "libFuzzer (Inferred via ASan)"
        else:
            engine = "Log File Missing"
    except Exception as e:
        engine = "Fetch Error"
        
    print(f"{task_id}\t{engine}")
    time.sleep(0.2)
