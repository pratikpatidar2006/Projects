import time


def start_timer():

    start_time = time.time()

    return start_time


def stop_timer(start_time):

    end_time = time.time()

    total_time = end_time - start_time

    return int(total_time)