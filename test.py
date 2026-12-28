import csv
from acchandler import separate,findnos,sepno,joints
from bblsort import namesurcount,clearts
with open("db.csv","r+") as csvfile:
    cvrs=csv.reader(csvfile)
    with open("db2.csv","r+") as nf:
        nfw=csv.writer(nf)
        for i,line in enumerate(cvrs):
            if(sepno(line[len(line)-1])!="no"):
                nam=separate(line,len(line)-1)
                if(sepno(nam[len(nam)-1])=="no"):
                    nfw.writerow(joints(nam,3,5))
                else:
                    nfw.writerow(nam)
            else:
                nfw.writerow(line)
            # nfw.writerow(findnos(line))
                # nfw.writerow(clearts(line))
                # nfw.writerow(line) 
        # for lines in nfr:
        #     cvws.writerow(lines)