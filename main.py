import csv
import matplotlib.pyplot as plt
import time
start = time.time()

from tracking import track
data = []


# data = track("videos/pre-trap.mp4")

# with open("coordinates.csv","w") as f:
#     csv_out=csv.writer(f)
#     for row in data:
#         csv_out.writerow(row)

with open('coordinates.csv', newline='') as f:
    spamreader = csv.reader(f, delimiter=' ', quotechar='|')
    for row in spamreader:
        row = str(row).replace("[","")
        row = row.replace("]","")
        row = row.replace("'","")
        if row != '':
            data.append(list(map(float,row.split(','))))

data_T = list(map(list, zip(*data)))
plt.scatter(data_T[0],data_T[1],s=1)

end = time.time()
print(f"Took {round(end-start,2)} seconds")
plt.show()