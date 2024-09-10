import anvil.server

# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#
import anvil.mpl_util
import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import datetime as dt

@anvil.server.callable
def gen_gantt():
  # df = pd.DataFrame({'task': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L'],
  #                 'team': ['R&D', 'Accounting', 'Sales', 'Sales', 'IT', 'R&D', 'IT', 'Sales', 'Accounting', 'Accounting', 'Sales', 'IT'],
  #                 'start': pd.to_datetime(['20 Oct 2022', '24 Oct 2022', '26 Oct 2022', '31 Oct 2022', '3 Nov 2022', '7 Nov 2022', '10 Nov 2022', '14 Nov 2022', '18 Nov 2022', '23 Nov 2022', '28 Nov 2022', '30 Nov 2022']),
  #                 'end': pd.to_datetime(['31 Oct 2022', '28 Oct 2022', '31 Oct 2022', '8 Nov 2022', '9 Nov 2022', '18 Nov 2022', '17 Nov 2022', '22 Nov 2022', '23 Nov 2022', '1 Dec 2022', '5 Dec 2022', '5 Dec 2022']),
  #                 'completion_frac': [1, 1, 1, 1, 1, 0.95, 0.7, 0.35, 0.1, 0, 0, 0]})
  # df['days_to_start'] = (df['start'] - df['start'].min()).dt.days
  # df['days_to_end'] = (df['end'] - df['start'].min()).dt.days
  # df['task_duration'] = df['days_to_end'] - df['days_to_start'] + 1  # to include also the end date
  # df['completion_days'] = df['completion_frac'] * df['task_duration']
  # plt.barh(y=df['task'], width=df['task_duration'], left=df['days_to_start'])
  df = pd.DataFrame({'task': ['1', '2', '3', '4', '5', '6', '7', '8'], 'task-duration':[1, 2, 2, 3, 3, 6, 5, 7], 'quarter-skip': [0, 0, 1, 1, 2, 2, 3, 1]})
  fig, ax = plt.subplots()
  plt.barh(y=df['task'], width=df['task-duration'], left=df['quarter-skip'])
  plt.title('Gantt Chart for 24-Month AVUD Timetable', fontsize=15)
  plt.gca().invert_yaxis()
  plt.grid()
  xticks = np.arange(start=0, stop=9)
  ax.set_xticks(xticks, labels=['              Q1', '             Q2', '             Q3', '             Q4', '             Q5', '             Q6', '             Q7', '             Q8', ' '])
  # ax.set_xticklabels(('Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8'))
  return anvil.mpl_util.plot_image()
  