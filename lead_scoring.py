import streamlit as st 

#Weights
weights = {
    "Demo Requested": 30,
    "Registration": 15,
    "Enquiry": 15,
    "Pricing Comparison" :15,
    "Event" : 10,
    "Call" : 10,
    "Referral": 20
}

MAX_SCORE = 125
st.title("AI Lead Scoring Assistant")
st.write("Enter Lead details")

#Inputs

demo = st.checkbox("Demo Requested")
registration = st.checkbox("Registration Done")
enquiry = st.checkbox("Enquiry via Call/Whatsapp")
pricing = st.checkbox("Pricing Compared")
event = st.checkbox("Lead from Events")
call = st.checkbox("Lead from call")
referral = st.checkbox("Lead from Referral")

if st.button("Calculate Lead Score"):
    raw_score = 0
    explanation = []
    if demo:
        raw_score += weights["Demo Requested"]
        explanation.append("Demo Requested(+30)")

    if registration:
        raw_score += weights["Registration"]
        explanation.append("Registration Done (+15)")
    
    if enquiry:
        raw_score += weights["Enquiry"]
        explanation.append("Enquiry via Call/Whatsapp (+15)")
    
    if pricing:
        raw_score += weights["Pricing Comparison"]
        explanation.append("Pricing Compared (+15)")

    if event:
        raw_score += weights["Event"]
        explanation.append("Lead from Event (+10)")
    
    if call:
        raw_score += weights["Call"]
        explanation.append("Lead from Call (+10)")

    if referral:
        raw_score += weights["Referral"]
        explanation.append("Lead from Referral (+20)")

    
    final_score = int((raw_score / MAX_SCORE) * 100)

#Suggestions

    if final_score >= 80:
        action = "Immediate Sales Call"

    elif final_score >= 60:
        action = "Schedule Demo"

    elif final_score >= 40:
        action = "Send follow-up email"

    elif final_score >= 20:
        action = "Send nurturing Content"

    else:
        action = "Low Priority Lead"

#Result

    st.subheader(f"Lead Score: {final_score}/100")
    st.subheader("Explanation:")
    for item in explanation:
        st.write("-", item)

    st.subheader("Next best action:")
    st.write(action)



