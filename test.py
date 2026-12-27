import csv
from acchandler import separate,findnos
from bblsort import namesurcount,clearts
with open("db.csv","r+") as csvfile:
    cvrs=csv.reader(csvfile)
    with open("db2.csv","r+") as nf:
        nfw=csv.writer(nf)
        for i,line in enumerate(cvrs):
            if((len(line)>5)):
                nfw.writerow(line[:3]+[line[3]+' '+line[4]]+[line[5]])
            else:
                nfw.writerow(line)
            # nfw.writerow(findnos(line))
                # nfw.writerow(clearts(line))
                # nfw.writerow(line) 
        # for lines in nfr:
        #     cvws.writerow(lines)