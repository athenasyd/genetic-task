
import random

from genetic import Genetic
from job import Job
from task import Task
from machine import Machine
from printAns import PrintAns


n = 50
m = 4
p = 5
population = 200
elitism_percent = 5
repeat_algorithm_count = 200
maximum_time_for_each_task = 10
mutation_rate = 0.1

total_task_numbers = n * m

jobs: list[Job] = []
machines: list[Machine] = []
genome: list[Task] = [None] * (total_task_numbers)


#creating machines
for i in range(p):
    name = "machine" + str(i)
    machine = Machine(name)
    machines.append(machine)

#creating jobs and their tasks
for i in range(n):
    job_name = "job" + str(i)
    job = Job(job_name)
    jobs.append(job)

    for j in range(m):
        task_name = "task" + "_" + str(i) + "_" + str(j)
        machine_name = machines[random.randint(0, p - 1)].get_name()
        process_time = random.randint(1, maximum_time_for_each_task)

        task = Task(task_name, machine_name, process_time, job_name)

        jobs[i].add_task(task)
 

print("calculating...")
#calculating 
genetic = Genetic(total_task_numbers, population, n, m, jobs, machines, elitism_percent, mutation_rate)
genomes_df = genetic.main(repeat_algorithm_count)

optimal_genome = genomes_df.nsmallest(1, "end_time")
optimal_time = optimal_genome["end_time"].iloc[0]
optimal_task_orders = optimal_genome["genome"].iloc[0]


#print
printAns =  PrintAns(optimal_task_orders, optimal_time)
printAns.print()

