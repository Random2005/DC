import multiprocessing
import time
def increment_counter(shared_counter, lock, iterations):
    for _ in range(iterations):
        with lock:
            shared_counter.value += 1
if __name__ == '__main__':
    counter = multiprocessing.Value('i', 0)
    counter_lock = multiprocessing.Lock()
    num_processes = 4
    increments_per_process = 10000
    processes = [] 
    print(f"Starting {num_processes} processes...")
    start_time = time.time()
    for _ in range(num_processes):
        p = multiprocessing.Process(
            target=increment_counter, 
            args=(counter, counter_lock, increments_per_process)
        )
        x= time.time()
        processes.append(p)
        p.start()
        print(f"\n process one by one{p} start at {x}")
    for p in reversed(processes):
       # y= time.time()
        p.join()    
        print(f"\n exit of process one by one {p} end at {p.exitcode}")  
    end_time = time.time()
    expected_total = num_processes * increments_per_process
    print(f"Execution finished in {end_time - start_time:.4f} seconds.")
    print(f"Final Counter Value   : {counter.value}")
    print(f"Expected Counter Value: {expected_total}")