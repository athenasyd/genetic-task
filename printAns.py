import pandas as pd
from tabulate import tabulate
from task import Task

class PrintAns:
    def __init__(self, task_orders, optimal_time):
        self._task_orders = task_orders
        self._optimal_time = optimal_time
    
    def makeDataframe(self):
        task_names = []
        task_process_times = []
        machine_names = []
        for task in self._task_orders:
            task_names.append(task.get_name())
            task_process_times.append(task.get_process_time())
            machine_names.append(task.get_machine_name())

        optimal_genome_df = pd.DataFrame(
            {
                "task_name": task_names,
                "process_time": task_process_times,
                "machine_name": machine_names,
            }
        )
        return optimal_genome_df
    
    def print(self):
        print("one of the best order of scheduling tasks with total", self._optimal_time, "seconds(units)")
        print(tabulate(self.makeDataframe(), headers='keys', tablefmt='grid'))
