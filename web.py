import streamlit as st  # it is used to create web apps.
import todos_function

todos = todos_function.get_todos()

def add_todo():
  todo = st.session_state["new_todo"] + "\n"
  todos.append(todo)
  todos_function.write_todos(todos)

st.title("My-Todo App")
st.subheader("This is my todo app.")
st.write("This app is to increase your productivity.")


for index,todo in enumerate(todos):
  checkbox = st.checkbox(todo, key=todo)
  if checkbox:
    todos.pop(index)
    todos_function.write_todos(todos)
    del st.session_state[todo]
    st.rerun()



st.text_input(label= "",placeholder="Add a new todo...",
              on_change=add_todo, key='new_todo')



