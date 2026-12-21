class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        car_info = [(position, speed) for position, speed in zip(position, speed)]
        car_info = sorted(car_info, key=lambda item: item[0], reverse=True)
        n = len(car_info)
        print(f"After sorting on basis of decreasing position : {car_info}") 
        # With respect to target t, car c1 can catch car c2 and form a fleet only if c1 can reach target t in lesser time than c2
        stack = [ ] # In stack, we maintain (position, speed, time_taken_by_car, max_time_taken_by_car_in_current_fleet)
        # In a fleet, the limiting agent = max_time_taken_by_car_in_current_fleet
        fleet_count = 0

        for idx in range(n):
            if stack:
                # if stack is non-empty, we try to fit curr_car into curr_fleet. If not possible 
                curr_fleet = [ ]
                time_taken_by_curr_car = (target - car_info[idx][0]) / car_info[idx][1]
                while stack:
                    if stack[-1][3] < time_taken_by_curr_car:
                        car_item = stack.pop(-1)
                        curr_fleet.append(car_item)
                    else:
                        break
                if curr_fleet:
                    print(f"curr_fleet : {curr_fleet}")
                    fleet_limiting_agent = time_taken_by_curr_car
                    fleet_count += 1
                else:
                    fleet_limiting_agent = max(fleet_limiting_agent, time_taken_by_curr_car)
                stack.append((car_info[idx][0], car_info[idx][1], time_taken_by_curr_car, fleet_limiting_agent))
            else:
                # if stack is empty, then curr_car starts a new fleet 
                time_taken_by_curr_car = (target - car_info[idx][0]) / car_info[idx][1]
                fleet_limiting_agent = time_taken_by_curr_car
                stack.append((car_info[idx][0], car_info[idx][1], time_taken_by_curr_car, fleet_limiting_agent))
            print(f"After processing idx {idx}, stack : {stack}")
        # Process the last fleet
        curr_fleet = [ ]
        while stack:
            car_item = stack.pop(-1)
            curr_fleet.append(car_item)
        if curr_fleet:
            print(f"curr_fleet : {curr_fleet}")
            fleet_limiting_agent = time_taken_by_curr_car
            fleet_count += 1
        return fleet_count
        