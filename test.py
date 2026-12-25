import csv
from acchandler import separate,findnos
from bblsort import namesurcount,clearts
with open("db.csv","r+") as csvfile:
    cvrs=csv.reader(csvfile)
    with open("db2.csv","r+") as nf:
        # nfw=csv.writer(nf)
        for i,line in enumerate(cvrs):
            print(line)
            # print(findnos(line))
                # nfw.writerow(clearts(line))
                # nfw.writerow(line) 
        # for lines in nfr:
        #     cvws.writerow(lines)