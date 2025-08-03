class Task:
    def __init__(self, name: str, machine_name: str, process_time: int, job_name: str):
        self._name = name
        self._machine_name = machine_name
        self._process_time = process_time
        self._job_name = job_name
        
    def get_name(self):
        return self._name
    
    def get_machine_name(self):
        return self._machine_name
    
    def get_process_time(self):
        return self._process_time
    
    def get_job_name(self):
        return self._job_name
    
    def get_job_index(self):
        job_index = int(self._job_name.split("_")[1])
        return job_index