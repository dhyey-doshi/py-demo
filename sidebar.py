import streamlit as st
st.set_page_config(page_title="MARKSHEET", page_icon=":bar_chart:", layout="wide")
st.title("Student marks Analytics")
st.sidebar.title("MARKSHEET")
n=st.sidebar.text_input("enter your name")
divi=st.sidebar.selectbox("select your division",["A1","A2","A3","A4"])
c1,c2,c3=st.columns(3)
with c1:
    st.subheader("enter your marks")
    t1=st.number_input("enter marks of T1",0,25,step=1)
    t2=st.number_input("enter marks of T2",0,25,step=1)
    t3=st.number_input("enter marks of T3",0,25,step=1)
    t4=st.number_input("enter marks of T4",0,25,step=1)
with c2:
    st.subheader("ANALYTICS")
    with st.expander("expand analytics"):
        avg=(t1+t2+t3+t4)/4
        st.write("total marks: " + str(t1+t2+t3+t4))
        st.write("average marks: " + str(avg))
        if avg>20:
            st.success("A grade")
        elif avg>15:
            st.info("B grade")
        elif avg>10:
            st.warning("C grade")
        else:
            st.error("D grade")
with c3:
    st.subheader("GRAPHICAL REPRESENTATION")
    b1=st.button("line graph")
    b2=st.button("bar graph")
    if b1:
        st.line_chart([t1,t2,t3,t4])
    if b2:
        st.bar_chart([t1,t2,t3,t4])