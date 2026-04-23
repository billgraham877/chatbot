import pandas as pd

# read the csv file
df=pd.read_csv("health_data.csv")

print("HealthBot: Hi I'm a simple bot, Ask me any symptom or quit")

while True:
    user_text=input("\nYou:").lower()


    # check user intact if it quits

    if(user_text=="quit"):
        print("HealthBot: Goodbye, stay healthy")
        break

    found_answer=False

    for index, row in df.iterrows():
        keyword_list=str(row["Keywords"]).split(",")

        for word in keyword_list:
            clean_word=word.strip().lower()
            if(clean_word==user_text):

             print("HealthBot:",row["Response"])
             found_answer=True
             break
        if found_answer:
           break
    if not found_answer:
       print("HealthBot: sorry, I don't know that one, ask a symptom or a diet ")