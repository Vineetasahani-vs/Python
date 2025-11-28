import streamlit as st 
import seaborn as sns
import plotly.express as px
 

st.markdown('<h4 style="text-align:center; color:white; background-color:maroon;">'\
             'Titanic Dataset Analysis</h4>', unsafe_allow_html=True)

st.markdown("<h2 style='color: yellow; text-align:center;'> \ Explore the insightsof" \
" Titanic Data here</h2>", unsafe_allow_html=True) 

st.title("Explore the insights of titanic data here")
df= sns.load_dataset('titanic')

st.sidebar.subheader("Filter options")
#gender filter 
gender = st.sidebar.multiselect('gender',
                        options = df['sex'].unique(),
                        default=df['sex'].unique())

#passenger class filter
pclass = st.sidebar.multiselect('passenger class',
                                options = df['class'].unique(),
                                default=df['class'].unique())

filtered_df= df[
    (df['sex'].isin(gender))&
    (df['class'].isin(pclass))
]
st.dataframe(filtered_df)

#st.dataframe(df)
#st.image("dashboard\pages\titanic-icegif-1.jpg")
#st.image("dashboard\pages\titanic.gif")






# 1️⃣ Graph 1: Age Distribution
# ============================================================
st.markdown('<h4 style="text-align:center; color:white; background-color:black;">'\
             'Age Distribution</h4>', unsafe_allow_html=True)

st.subheader("📊 1. Age Distribution of Passengers")
fig1 = px.histogram(filtered_df, x="age", nbins=30, color="sex", title="Passenger Age Distribution by Gender")
st.plotly_chart(fig1)
st.markdown("""
*Summary:*  
Most passengers were between *20 to 40 years old*, with a higher number of males.  
*Conclusion:* The Titanic had more young adult passengers, mostly men.
""")

# ============================================================
# 2️⃣ Graph 2: Survival by Gender
# ============================================================
st.markdown('<h4 style="text-align:center; color:white; background-color:black;">'\
            'Survival Rate</h4>',unsafe_allow_html=True)
st.subheader("❤ 2. Survival Rate by Gender")
fig2 = px.bar(df, x="sex", color="survived", barmode="group", 
              title="Survival Rate Comparison Between Male and Female",
              labels={"sex": "Gender", "survived": "Survived (1=Yes, 0=No)"})
st.plotly_chart(fig2)
st.markdown("""
*Summary:*  
Female passengers had a much higher survival rate than males.  
*Conclusion:* The "Women and children first" rule was clearly followed during evacuation.
""")

# ============================================================
# 3️⃣ Graph 3: Class vs Survival
# ============================================================
st.markdown('<h4 style="text-align:center; color:white; background-color:black;">'\
             'Survival</h4>', unsafe_allow_html=True)
st.subheader("🚢 3. Passenger Class vs Survival")
fig3 = px.bar(df, x="class", color="survived", title="Survival Count by Passenger Class")
st.plotly_chart(fig3)
st.markdown("""
*Summary:*  
First-class passengers had the highest survival rate.  
*Conclusion:* Socioeconomic status played a major role in survival chances.
""")

# ============================================================
# 4️⃣ Graph 4: Age vs Fare Scatter Plot
# ============================================================
st.markdown('<h4 style="text-align:center; color:white; background-color:black;">'\
             'Age vs Fare</h4>', unsafe_allow_html=True)
st.subheader("💰 4. Relationship Between Age and Fare")
fig4 = px.scatter(df, x="age", y="fare", color="class", size="fare",
                  hover_data=["sex", "survived"],
                  title="Fare vs Age by Passenger Class")
st.plotly_chart(fig4)
st.markdown("""
*Summary:*  
Older passengers often paid higher fares in upper classes.  
*Conclusion:* Fare prices increased with class and passenger age.
""")

# ============================================================
# 5️⃣ Graph 5: Embarkation Port Distribution
# ============================================================
st.markdown('<h4 style="text-align:center; color:white; background-color:black;">'\
             'Passenger Distribution</h4>', unsafe_allow_html=True)
st.subheader("🛳 5. Passenger Distribution by Port of Embarkation")
fig5 = px.pie(df, names="embarked", title="Port of Embarkation Distribution")
st.plotly_chart(fig5)
st.markdown("""
*Summary:*  
Most passengers boarded from *Southampton (S), followed by **Cherbourg (C)* and *Queenstown (Q)*.  
*Conclusion:* Southampton was the primary boarding port.
""")

# ============================================================
# 6️⃣ Graph 6: Correlation Heatmap
# ============================================================
st.markdown('<h4 style="text-align:center; color:white; background-color:black;">'\
             'Numerical Features</h4>', unsafe_allow_html=True)
st.subheader("🔥 6. Correlation Between Numerical Features")
corr = df.select_dtypes(["number"]).corr()
fig6 = px.imshow(corr, text_auto=True, title="Correlation Heatmap of Titanic Data")
st.plotly_chart(fig6)
st.markdown("""
*Summary:*  
Fare and passenger class show a strong negative correlation (higher class = higher fare).  
*Conclusion:* Passenger class strongly influenced ticket price and survival odds.
""")










