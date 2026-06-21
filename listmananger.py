file_name = "data"

#add task 
def add (task,panding):
    file=open(file_name,"a")
    record=task+","+panding+"\n"
    file.write(record)
    file.close()

#read task 
def read():
    tasks=[]
    try:
        file =open(file_name,"r")
        for i in file:
                data=i.strip().split(",")
                task={"task" :data[0],
                      "status":data[1]}
                tasks.append(task)
        file.close()
    except FileNotFoundError:
         pass 
    return tasks

#complete task 
def complete (taskname):
     tasks=read()
     file=open(file_name,"c")
     for j in tasks:
          if j["task"]==taskname:
               j["status"]="complete"
          record=(j["task"]+","+j["status"]+"\n")
          file.write(record)
     file.close()

#delete task
def delete(taskname):
     tasks=read()
     file=open(file_name,"d")
     for j in tasks:
          if j["task"]!=taskname:
            record=(j["task"]+","+j["status"]+"\n")
            file.write(record)
     file.close()
