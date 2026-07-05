import heapq
from collections import deque


class Process:
    def __init__(self, name, arrival_time, service_time, priority):
        self.name = name  # 进程名
        self.arrival_time = arrival_time  # 到达时间
        self.service_time = service_time  # 服务时间
        self.initial_priority = priority  # 初始优先权
        self.priority = priority  # 当前优先权
        self.wait_time = 0  # 等待时间
        self.turnaround_time = 0  # 周转时间
        self.weighted_turnaround_time = 0  # 带权周转时间
        self.state = 'W'  # 状态，W = 等待, R = 运行, F = 完成

    def __str__(self):
        return f"Process({self.name}, Arrival Time: {self.arrival_time}, Service Time: {self.service_time}, Priority: {self.priority}, State: {self.state})"


class Scheduler:
    def __init__(self):
        self.processes = []  # 所有进程
        self.ready_queue = []  # 就绪队列（优先权队列）
        self.time = 0  # 当前时间
        self.completed_processes = []  # 已完成的进程

    def add_process(self, process):
        heapq.heappush(self.processes, (process.arrival_time, process))

    def display_processes(self):
        print("\nCurrent Processes:")
        for p in self.processes:
            print(p[1])
        print("\nReady Queue:")
        for p in self.ready_queue:
            print(p)

    def sort_ready_queue(self):
        # 排序函数：按优先权排序，优先权相同按到达时间排序
        self.ready_queue.sort(key=lambda p: (p.priority, p.arrival_time))

    def schedule(self):
        while self.processes or self.ready_queue:
            # 将到达时间已经到的进程加入就绪队列
            while self.processes and self.processes[0][0] <= self.time:
                _, proc = heapq.heappop(self.processes)
                proc.state = 'R'  # 设置为运行状态
                self.ready_queue.append(proc)

            # 如果就绪队列非空，调度优先权最高的进程
            if self.ready_queue:
                self.sort_ready_queue()  # 每次调度前排序
                current_process = self.ready_queue.pop(0)  # 选择优先权最高的进程

                # 执行该进程一个时间单位
                print(f"Time {self.time}: Running {current_process.name}, Priority: {current_process.priority}")
                current_process.service_time -= 1
                if current_process.priority > 0:
                    current_process.priority -= 1  # 如果优先权数值越大表示优先级越高，减少优先权
                else:
                    current_process.priority += 1  # 如果优先权数值越小表示优先级越高，增加优先权

                # 如果服务时间为0，则该进程完成
                if current_process.service_time == 0:
                    current_process.state = 'F'
                    self.completed_processes.append(current_process)
                    print(f"{current_process.name} completed at time {self.time}")
                else:
                    # 如果没有完成，则它进入就绪队列继续等待
                    current_process.state = 'W'
                    self.ready_queue.append(current_process)
            else:
                print(f"Time {self.time}: No process is ready to run.")

            # 更新等待时间和周转时间
            for proc in self.ready_queue:
                proc.wait_time += 1

            self.time += 1

    def calculate_metrics(self):
        print("\nCompleted Processes:")
        total_turnaround_time = 0
        total_weighted_turnaround_time = 0
        for proc in self.completed_processes:
            proc.turnaround_time = self.time - proc.arrival_time
            proc.weighted_turnaround_time = proc.turnaround_time / proc.initial_priority
            total_turnaround_time += proc.turnaround_time
            total_weighted_turnaround_time += proc.weighted_turnaround_time
            print(
                f"{proc.name} - Turnaround Time: {proc.turnaround_time}, Weighted Turnaround Time: {proc.weighted_turnaround_time}")

        num_processes = len(self.completed_processes)
        print(f"\nAverage Turnaround Time: {total_turnaround_time / num_processes if num_processes else 0}")
        print(
            f"Average Weighted Turnaround Time: {total_weighted_turnaround_time / num_processes if num_processes else 0}")


# 实验主程序
def main():
    scheduler = Scheduler()

    # 测试数据输入
    num_processes = int(input("Enter the number of processes: "))
    for _ in range(num_processes):
        name = input("Enter process name: ")
        arrival_time = int(input(f"Enter arrival time for {name}: "))
        service_time = int(input(f"Enter service time for {name}: "))
        initial_priority = int(input(f"Enter initial priority for {name}: "))

        proc = Process(name, arrival_time, service_time, initial_priority)
        scheduler.add_process(proc)

    # 显示初始化状态
    scheduler.display_processes()

    # 调度执行
    scheduler.schedule()

    # 计算周转时间和带权周转时间
    scheduler.calculate_metrics()


if __name__ == "__main__":
    main()
