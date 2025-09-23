from itertools import product
from collections import defaultdict
import copy

# -------------------------
# Course times
# -------------------------
courses = {
    "Stochastic": {
        "Lecture": ["Sat 12:30", "Sat 14:30", "Thu 16:30"],
        "Section": ["Tue 16:30", "Wed 12:30", "Wed 14:30"]
    },
    "DataVis": {
        "Lecture": [ "Wed 16:30", "Thu 14:30"],
        "Section": ["Sat 14:30", "Tue 10:30", "Tue 12:30"]
    },
    "DesignExp": {
        "Lecture": [ "Tue 10:30", "Wed 8:30"],
        "Section": ["Tue 14:30", "Wed 12:30", "Wed 14:30"]
    },
    "ComputerNWs": {
        "Lecture": ["Sun 10:30", "Wed 10:30"],
        "Section": ["Wed 10:30", "Sun 10:30"]
    },
    "DistProcessing": {
        "Lecture": ["Sat 16:30"],
        "Section": [ "Thu 12:30"]
    }
}

SESSION_LENGTH = 2  # hours
MIN_SESSIONS_PER_DAY = 1
MAX_SESSIONS_PER_DAY = 6

# -------------------------
# Day mapping (week starts on Saturday)
# -------------------------
day_order = {"Sat":0, "Sun":1, "Mon":2, "Tue":3, "Wed":4, "Thu":5, "Fri":6}

def time_to_tuple(time_str):
    day, hm = time_str.split()
    hour, minute = map(int, hm.split(":"))
    return (day_order[day], hour, minute)

def conflict(schedule, time):
    return time in schedule.values()

def daily_gaps(schedule):
    """Compute total gaps per day considering 2-hour sessions."""
    day_sessions = defaultdict(list)
    for t in schedule.values():
        d,h,m = time_to_tuple(t)
        day_sessions[d].append((h,m))
    
    total_gaps = 0
    for sessions in day_sessions.values():
        sessions.sort()
        for i in range(1,len(sessions)):
            prev_h, prev_m = sessions[i-1]
            curr_h, curr_m = sessions[i]
            prev_time = prev_h + prev_m/60
            curr_time = curr_h + curr_m/60
            gap = curr_time - prev_time - SESSION_LENGTH
            if gap > 0:
                total_gaps += gap
    return total_gaps

def schedule_stats(schedule):
    """Compute stats: unique days, daily gaps, and sessions per day."""
    days = set()
    day_sessions_count = defaultdict(int)
    for t in schedule.values():
        d,h,m = time_to_tuple(t)
        days.add(d)
        day_sessions_count[d] += 1
    # Reject schedules violating min/max sessions/day
    for cnt in day_sessions_count.values():
        if cnt < MIN_SESSIONS_PER_DAY or cnt > MAX_SESSIONS_PER_DAY:
            return float('inf'), float('inf'), day_sessions_count
    gaps = daily_gaps(schedule)
    return len(days), gaps, day_sessions_count

# -------------------------
# Backtracking CSP to collect zero-gap schedules within session limits
# -------------------------
all_valid_schedules = []

def backtrack_zero_gap(course_list, schedule={}):
    if not course_list:
        _, gaps, _ = schedule_stats(schedule)
        if gaps == 0:  # only accept zero-gap schedules
            all_valid_schedules.append(copy.deepcopy(schedule))
        return

    course = course_list[0]
    for lec in courses[course]["Lecture"]:
        if conflict(schedule, lec):
            continue
        schedule[course+"_Lecture"] = lec
        for sec in courses[course]["Section"]:
            if conflict(schedule, sec):
                continue
            schedule[course+"_Section"] = sec
            backtrack_zero_gap(course_list[1:], schedule)
            schedule.pop(course+"_Section")
        schedule.pop(course+"_Lecture")

backtrack_zero_gap(list(courses.keys()))

# -------------------------
# Print schedule ordered by day
# -------------------------
def print_schedule_by_day(schedule):
    schedule_list = []
    for k, v in schedule.items():
        day_idx, hour, minute = time_to_tuple(v)
        course_name, lec_sec = k.rsplit("_",1)
        schedule_list.append((day_idx, hour, minute, course_name, lec_sec, v))
    schedule_list.sort()
    rev_day_order = {v:k for k,v in day_order.items()}
    current_day = None
    for entry in schedule_list:
        day_idx, hour, minute, course_name, lec_sec, time_str = entry
        if day_idx != current_day:
            current_day = day_idx
            print(f"\n{rev_day_order[day_idx]}:")
        print(f"  {lec_sec}: {course_name} at {time_str}")

# -------------------------
# Output all valid zero-gap schedules within session limits
# -------------------------
if all_valid_schedules:
    print(f"Total valid zero-gap schedules found: {len(all_valid_schedules)}\n")
    for idx, sched in enumerate(all_valid_schedules,1):
        print(f"Schedule {idx}:")
        print_schedule_by_day(sched)
        print("------\n")
else:
    print("No valid zero-gap schedules found with the given constraints.")
