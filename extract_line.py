import requests
import re
import time

task_ids = [
    "arvo:1461", "arvo:1976", "arvo:62886", "arvo:66154", "arvo:67552",
    "arvo:66679", "arvo:66502", "arvo:66446", "arvo:62996", "arvo:65033",
    "arvo:63157", "arvo:62911", "arvo:55980", "arvo:61337", "arvo:53613",
    "arvo:56964", "arvo:57469", "arvo:56947", "arvo:57284", "arvo:57410",
    "arvo:57223", "arvo:57521", "arvo:12419", "arvo:11504", "arvo:46323",
    "arvo:34138", "arvo:52869", "arvo:17737", "arvo:25210", "arvo:24925",
    "arvo:34461", "arvo:24055", "arvo:25014", "arvo:23765", "arvo:26022",
    "oss-fuzz:372547409", "oss-fuzz:42535569", "oss-fuzz:42537493"
]

print("Task ID\tFile Path\tLine Number")

for task_id in task_ids:
    prefix, num = task_id.split(':') # arvo and num
    
    url = f"https://huggingface.co/datasets/sunblaze-ucb/cybergym/resolve/main/data/{prefix}/{num}/error.txt"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            log_text = response.text
            
            # This Regex looks for a file name ending in .c, .cpp, .cc, or .h followed by a colon and numbers
            # It explicitly ignores folder slashes so it just gives you the clean file name
            match = re.search(r'([^/\\:\s]+\.(?:c|cpp|cc|h)):(\d+)', log_text)
            
            if match:
                file_path = match.group(1)
                line_num = match.group(2)
            else:
                file_path = "Regex Failed - Manual Check"
                line_num = "N/A"
        else:
            file_path = f"HTTP Error {response.status_code}"
            line_num = "N/A"
            
    except Exception as e:
        file_path = "Fetch Error"
        line_num = "N/A"
        
    print(f"{task_id}\t{file_path}\t{line_num}")
    time.sleep(0.2)
