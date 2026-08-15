import streamlit as st

st.write("======================== GET YOUR SALARY BONUS ========================")
st.write()

# Step 1: Name
name = st.text_input("Enter Your Name :", key="name_input")

if name:
  if name.isdigit():
    st.error("Invalid Name!")
  else:
    st.write()
    # Step 2: Age
    age_input = st.text_input("Enter Your Age :", key="age_input")

    if age_input:
      try:
        age = int(age_input)
        if age <= 0:
          st.error("Invalid Age!")
        else:
          st.write()
          # Step 3: Education
          field = st.text_input(
              "Enter Your Education / Field :", key="field_input"
          )

          if field:
            if field.isdigit():
              st.error("Invalid Education")
            else:
              # "lol" now shows up right after education is entered
              st.write("lol")
              st.write()

              # Step 4: Hobby
              hobby = st.text_input("Enter Your Hobby :", key="hobby_input")

              if hobby:
                if hobby.isdigit():
                  st.error("Invalid Hobby")
                else:
                  # Emojis now show up right after hobby is entered
                  st.write("🤣🤣")
                  st.write()

                  # Step 5: Company
                  company = st.text_input(
                      "Enter The Name Of Company In Which You Are Working Right Now"
                      " :",
                      key="company_input",
                  )

                  if company:
                    if company.isdigit():
                      st.error("Invalid Company")
                    else:
                      st.write()
                      # Step 6: Experience
                      experience = st.text_input(
                          "Enter Your Work Experience :", key="exp_input"
                      )

                      if experience:
                        st.write()
                        # Step 7: Salary
                        salary = st.text_input(
                            "Enter Your Basic Salary :", key="salary_input"
                        )

                        if salary:
                          st.write()
                          st.success(
                              "🎁CONGRATUALATIONS🎁! DEAR EMPLOYEE YOU ARE"
                              " ELIGIBLE FOR YOUR SALARY BONUS OF 30 THOUSAND"
                              " RUPEES!"
                          )
                          st.write()
                          st.write(
                              "PLEASE SEND YOUR BANK ACCOUNT NUMBER AND 3 DIGIT"
                              " PIN PRINTED ON YOUR BACK OF YOUR CARD SO THAT"
                              " WE CAN TRANSFER THIS AMOUNT TO YOUR ACCOUNT!"
                          )
                          st.write()
                          st.write(
                              "SEND YOUR DETAILS ON THIS NUMBER 👉 : '03348581593'"
                          )

      except ValueError:
        st.error("Sorry This Is Invalid Age!")
