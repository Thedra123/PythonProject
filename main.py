import pandas as pd

columns=["ID", "Name", "Age", "City", "Department", "SalaryAZN", "JoinDate", "Performance", "Remote", "Skills"]

data = [
    [1001,"Zehra",26,"Ganja","Ops",1663,"2022-07-22",87,True,"git, pandas, react"],
    [1002,"Leyla",37,"Ganja","Support",3590,"2022-03-10",96,False,"django, sql"],
    [1003,"Orkhan",23,"Sheki","Support",4112,"2023-08-01",97,True,"git, pandas"],
    [1004,"Zaur",44,"Quba","Sales",1363,"2022-02-05",1,False,"docker, excel, git, react"],
    [1005,"Arzu",47,"Mingachevir","Ops",1820,"2024-02-16",19,True,"django, docker, numpy, sql"],
    [1006,"Zehra",33,"Qabala","Marketing",895,"2021-11-09",2,False,"docker, react, sql"],
    [1007,"Humay",37,"Quba","Finance",2723,"2021-11-01",53,True,"django, docker, sql"],
    [1008,"Konul",45,"Lankaran","HR",2557,"2021-07-30",44,False,"excel, numpy, pandas, python"],
    [1009,"Aynur",28,"Ganja","Ops",3332,"2020-08-30",90,True,"git, pandas, python"],
    [1010,"Aynur",45,"Lankaran","Sales",4278,"2022-11-04",32,True,"pandas, python"],
    [1011,"Murad",40,"Quba","Finance",3078,"2021-07-06",70,True,"django, excel, git"],
    [1012,"Sadaf",21,"Qabala","Finance",3596,"2019-12-11",32,False,"django, python"],
    [1013,"Aydin",39,"Qabala","Engineering",2478,"2022-01-19",68,False,"git, pandas, python"],
    [1014,"Murad",47,"Baku","Finance",4042,"2021-12-05",55,True,"git, numpy, react"],
    [1015,"Nigar",34,"Qabala","Marketing",1340,"2019-10-11",75,False,"docker, python"],
    [1016,"Ilkin",47,"Mingachevir","Support",1859,"2018-11-14",56,False,"django, excel, flask, python"],
    [1017,"Elvin",26,"Qabala","Sales",3372,"2021-06-11",17,False,"docker, git"],
    [1018,"Murad",31,"Quba","Finance",1983,"2019-11-15",38,False,"django, excel, git, pandas"],
    [1019,"Sarkhan",48,"Baku","Engineering",2522,"2019-10-26",24,True,"excel, git, sql"],
    [1020,"Nurlan",27,"Quba","Marketing",4114,"2023-06-22",69,True,"docker, python, react, sql"],
    [1021,"Elvin",34,"Quba","Data",3957,"2022-06-20",98,False,"excel, git, sql"],
    [1022,"Arzu",22,"Sumqayit","Support",2619,"2022-02-04",70,False,"docker, react"],
    [1023,"Mehriban",33,"Baku","Support",3425,"2021-02-10",86,False,"flask, git, python"],
    [1024,"Eldar",36,"Quba","Sales",3529,"2023-01-28",11,True,"django, git"],
    [1025,"Ilkin",23,"Sumqayit","Support",3404,"2022-03-01",16,True,"flask, pandas, sql"],
    [1026,"Sema",37,"Sumqayit","Finance",2397,"2024-10-25",97,False,"django, pandas"],
    [1027,"Gunay",27,"Baku","Engineering",3860,"2019-07-18",73,False,"django, react"],
    [1028,"Bahruz",23,"Lankaran","Support",3493,"2021-07-15",59,False,"django, docker, excel, sql"],
    [1029,"Narmin",21,"Mingachevir","Support",1595,"2022-06-25",70,False,"django, numpy"],
    [1030,"Orkhan",49,"Qabala","Data",1851,"2019-11-30",80,False,"django, pandas, react, sql"],
    [1031,"Nigar",25,"Mingachevir","Data",2443,"2023-12-01",93,True,"flask, sql"],
    [1032,"Aqil",41,"Qabala","HR",4427,"2018-01-02",3,True,"git, numpy, python, sql"],
    [1033,"Samir",29,"Quba","Marketing",2163,"2019-10-04",20,False,"git, sql"],
    [1034,"Arzu",23,"Ganja","Finance",2781,"2024-03-17",59,False,"docker, pandas"],
    [1035,"Sevinc",41,"Baku","Support",2154,"2022-05-09",36,True,"django, excel"],
]

df = pd.DataFrame(data, columns=columns)
names_upper = df["Name"].str.upper().tolist()

salaries = df ["SalaryAZN"].apply(lambda x: round(x*1.1)).tolist()

baku_employees = list(filter(lambda emp: emp["City"]=="Baku", data))
print("City=Baku:", baku_employees)

without_eng_30 = list(filter(lambda emp: not(emp["Age"]>=30 and emp["Department"]=="Engineering"), data))
print("Çıxarılmış Engineering 30+ :", without_eng_30)

remote_perf = list(filter(lambda emp: emp["Remote"]==True and emp["Performance"]>=80, data))
print("Remote və Performance>=80:", remote_perf)

django_docker = list(filter(lambda emp: "django" in emp["Skills"] and "docker" in emp["Skills"], data))
print("Django + Docker bilənlər:", django_docker)

salary_sum=df["SalaryAZN"].sum()

salary_min, salary_max = df["SalaryAZN"].min(), df["SalaryAZN"].max()

join_dates = pd.to_datetime(df["JoinDate"]).dt.strftime("%Y-%m").tolist()

baku_salary_sum = df[df["City"]=="Baku"]["SalaryAZN"].sum()

def perf_cat(x):
    if x<=59: return "Low"
    elif x<=79: return "Medium"
    else: return "High"
df["PerfCategory"] = df["Performance"].apply(perf_cat)

ages_next = (df["Age"]+1).tolist()
