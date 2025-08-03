from task import Task
import random
import pandas as pd

class Genetic:

    def __init__(self, total_task_numbers, population, number_of_jobs, number_of_tasks, jobs, machines, elitism_percent, mutation_rate):

        self.total_task_numbers = total_task_numbers
        self._population = population
        self._number_of_jobs = number_of_jobs
        self._number_of_tasks = number_of_tasks
        self._jobs = jobs
        self._machines = machines
        self._elitism_percent = elitism_percent
        self._mutation_rate = mutation_rate


    def fitness(self, genome: list[Task]):
    
        jobs_end_time = dict()
        machines_end_time = dict()

        for task in genome:
            job_name = task.get_job_name()
            machine_name = task.get_machine_name()
            task_process_time = task.get_process_time()

            if(job_name not in jobs_end_time.keys()):
                jobs_end_time[job_name] = 0
            if(machine_name not in machines_end_time.keys()):
                machines_end_time[machine_name] = 0

            start_time = max(jobs_end_time[job_name], machines_end_time[machine_name])
            end_time = start_time + task_process_time

            jobs_end_time[job_name] = end_time
            machines_end_time[machine_name] = end_time

        genome_end_time = max(max(machines_end_time.values()), max(jobs_end_time.values()))
        return genome_end_time
    

    def selecting(self, genomes_df):
        index1 , index2 = random.randint(0, self.total_task_numbers - 1), random.randint(0, self.total_task_numbers -1)
        if(genomes_df.loc[index1, 'end_time'] < genomes_df.loc[index2, 'end_time']):
            selected_genome = genomes_df.loc[index1]
        else:
            selected_genome = genomes_df.loc[index2]

        return selected_genome

    def crossover(self, parent1, parent2):
        mid = self.total_task_numbers // 2
        child_genome = parent1["genome"][:mid] + parent2["genome"][mid:]
        return child_genome


    def elitism(self, genomes_df, population, elitism_percent=5):
        elitism_count = int(population * elitism_percent / 100)
        children_genomes_df = genomes_df.nsmallest(elitism_count, 'end_time') 
        return children_genomes_df
    
    def make_initial_population(self):

        #TODO: make this generate initial population loop more readble
        end_times = []
        genomes = []
        for _ in range(self._population):
            genome: list[Task] = [None] * (self.total_task_numbers)
            genome_with_job_names: list[str] = [None] * (self.total_task_numbers)

            for i in range(self._number_of_jobs):
                used_index_for_each_job = []

                for j in range(self._number_of_tasks):
                    job_name = "job_" + str(i)
                    index = random.randint(0, self.total_task_numbers - 1)

                    while((genome_with_job_names[index] != None)):           
                        index = random.randint(0, self.total_task_numbers - 1)
                    
                    used_index_for_each_job.append(index)
                    genome_with_job_names[index] = job_name

                sorted_used_index_for_each_job = sorted(used_index_for_each_job)     #we sorte it since we want to execute tasks from one job in order

                for j in range(self._number_of_tasks):
                    task = self._jobs[i].get_tasks()[j]
                    genome[sorted_used_index_for_each_job[j]] = task
                

            genomes.append(genome)
            genome_end_time = self.fitness(genome)
            end_times.append(genome_end_time)


        genomes_df = pd.DataFrame(
            {
                'genome': genomes,
                'end_time': end_times
            }
        )
        return genomes_df


    def main(self, repeat_algorithm_count):
        
        genomes_df = self.make_initial_population()
        for _ in range(repeat_algorithm_count):
            children_elitism_df = self.elitism(genomes_df, self._population, self._elitism_percent)
            number_of_needed_children = self._population - len(children_elitism_df)
            children_list = []
            for i in range(number_of_needed_children):

                parent1 = self.selecting(genomes_df)
                parent2 = self.selecting(genomes_df)

                child_genome = self.crossover(parent1, parent2)
                end_time = self.fitness(child_genome)

                child = {
                    'genome': child_genome,
                    'end_time': end_time
                    }
                children_list.append(child)


            children_df = pd.DataFrame(children_list)
            children_df = pd.concat([children_df, children_elitism_df], ignore_index=True)
            children_df = self.mutate(children_df)
            genomes_df = children_df

        return children_df
    
    def mutate(self, genome_df):
        for i in range(len(genome_df)):
            genome = genome_df.at[i, "genome"]
            genome = genome[:]

            if(random.random() > self._mutation_rate):
                index1 = random.randint(0, len(genome) -1)
                index2 = random.randint(0, len(genome) - 1)
                genome[index1], genome[index2] = genome[index2], genome[index1]
                new_genome_end_time = self.fitness(genome)
                genome_df.at[i, "genome"] = genome
                genome_df.at[i, "end_time"] = new_genome_end_time

        return genome_df
