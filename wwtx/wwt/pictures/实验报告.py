class Job:
    def __init__(self, name, arrival_time, service_time):
        self.name = name
        self.arrival_time = arrival_time
        self.service_time = service_time
        self.state = 'W'  # W: Waiting, R: Running, F: Finished
        self.start_time = None
        self.finish_time = None
        self.turnaround_time = None
        self.weighted_turnaround_time = None

    def __repr__(self):
        return f"Job({self.name}, Arrival: {self.arrival_time}, Service: {self.service_time}, State: {self.state})"


def display_jobs(jobs):
    print("\nCurrent Jobs State:")
    for job in jobs:
        print(job)


def sjf_scheduling(jobs):
    time = 0
    completed_jobs = []

    while jobs:
        # Filter out jobs that have arrived and are in 'W' state
        waiting_jobs = [job for job in jobs if job.arrival_time <= time and job.state == 'W']

        if not waiting_jobs:
            time += 1  # Increment time if no jobs are ready
            continue

        # Sort waiting jobs by service time (shortest job first)
        waiting_jobs.sort(key=lambda x: (x.service_time, x.arrival_time))

        # Select the job with the shortest service time
        current_job = waiting_jobs[0]
        current_job.state = 'R'  # Change state to Running
        current_job.start_time = time

        # Simulate job execution
        time += current_job.service_time
        current_job.state = 'F'  # Change state to Finished
        current_job.finish_time = time

        # Calculate turnaround time and weighted turnaround time
        current_job.turnaround_time = current_job.finish_time - current_job.arrival_time
        current_job.weighted_turnaround_time = current_job.turnaround_time / current_job.service_time

        completed_jobs.append(current_job)
        jobs.remove(current_job)  # Remove the completed job

    return completed_jobs


def main():
    jobs = []
    n = int(input("Enter number of jobs: "))

    for _ in range(n):
        name = input("Enter job name: ")
        arrival_time = int(input("Enter arrival time: "))
        service_time = int(input("Enter service time: "))
        jobs.append(Job(name, arrival_time, service_time))

    display_jobs(jobs)

    completed_jobs = sjf_scheduling(jobs)

    display_jobs(completed_jobs)
    print("\nSummary of Jobs:")
    for job in completed_jobs:
        print(f"Job Name: {job.name}, Turnaround Time: {job.turnaround_time}, Weighted Turnaround Time: {job.weighted_turnaround_time:.2f}")


if __name__ == "__main__":
    main()