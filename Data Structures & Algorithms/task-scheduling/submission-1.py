import heapq as hq 

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_to_freq_map = { }
        
        for task_id in tasks:
            if task_id not in task_to_freq_map:
                task_to_freq_map[task_id] = 1
            else:
                task_to_freq_map[task_id] += 1
        
        max_heap = [ ]
        for task_id in task_to_freq_map.keys():
            hq.heappush(max_heap, (-task_to_freq_map[task_id], task_id))
        
        # A A A B C -> A : 3, B : 1, C : 1
        # cycle of length (n + 1) -> 
        # 1st iteration_id : {A , B, C , None} 
        # 2nd iteration_id : {A, None, None, None}
        # 3rd iteration_id : {A}
        iteration_id = 1
        cpu_cycle_count = 0
        while max_heap:
            # Process the current cycle
            to_be_added_again = [ ]
            cycle_len = n + 1
            tasks_covered = 0
            while max_heap and cycle_len > 0:
                freq, task_id = hq.heappop(max_heap)
                print(f"Task {task_id} added in iteration_id {iteration_id}")
                freq = freq * (-1)
                freq = freq - 1
                cycle_len -= 1
                tasks_covered += 1
                if freq >= 1:
                    to_be_added_again.append((-freq, task_id))

            if len(to_be_added_again) > 0:
                cpu_cycle_count = cpu_cycle_count + (n + 1)
            else:
                cpu_cycle_count = cpu_cycle_count + tasks_covered

            
            for item in to_be_added_again:
                hq.heappush(max_heap, item)

            iteration_id += 1

        return cpu_cycle_count