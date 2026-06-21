import streamlit as st 
import listmananger as ls

st.title("TO DO LIST MANAGER")
menu=st.sidebar.selectbox("MENU",
                   ["Add task","View task","Complete task","Delete task"]
                   )

#add task 
if menu=="Add task":
    st.header("ADD TASK")
    task=st.text_input("Task name")
    if st.button("Add task"):
        ls.add(task)
        st.success("Add succesfully")

#view task 
elif menu=="View task":
    st.header("View task")
    tasks=ls.read()
    for i in tasks:
        st.write(
            i["task"],
            ":",
            i["status"])

#complete task 
elif menu=="Complete task":
    st.header("View complete task")
    task=st.complete()
    taskname=[]
    for j in task:
        taskname.append(j["task"])
        selectedtask=st.selectbox(
            "select task",taskname
        )
    if st.button("complete"):
        ls.complete(selectedtask)
        st.success("Task completed")

#delete task 
elif menu=="Delete task":
    st.header("Delete task")
    task=ls.read()
    taskname=[]
    for j in task:
        taskname.append(task["task"])
    selectedtask=st.selectbox("select task",taskname)
    if st.button("Delete"):
        ls.delete(selectedtask)
        st.success("Task deleted")

                 


