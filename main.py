# This function displays the welcome message
def welcome():
    print("=" * 45)
    print("       WELCOME TO CONFIDENCE BUILDER")
    print("=" * 45)
    print("Learn, practise and communicate confidently!")
    print("Small steps today, better communication tomorrow.")


# This function lets the user select their improvement goal
def choose_goal():
    print("\nWhy do you want to improve?")
    print("1. Prepare for an interview")
    print("2. Improve public speaking")
    print("3. Build communication confidence")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        return "interview"
    elif choice == "2":
        return "speaking"
    elif choice == "3":
        return "confidence"
    else:
        print("Invalid choice. Defaulting to interview practice.")
        return "interview"


# This function lets the user select their preferred language
def choose_language():
    print("\nChoose your preferred language:")
    print("1. English")
    print("2. Hindi")
    print("3. Marathi")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        return "English"
    elif choice == "2":
        return "Hindi"
    elif choice == "3":
        return "Marathi"
    else:
        print("Invalid choice. Defaulting to English.")
        return "English"


# This function displays practical communication exercises
def practical_tips(language):
    while True:
        print("\n===== COMMUNICATION PRACTICE =====")

        if language == "Hindi":
            print("1. Mirror Practice (आईने के सामने अभ्यास)")
            print("2. Shadowing Practice (सुनकर दोहराने का अभ्यास)")
            print("3. Pencil Practice (वाक्य पढ़ने का अभ्यास)")
            print("4. Record Yourself (अपनी आवाज़ रिकॉर्ड करें)")
            print("5. Daily Speaking Practice (रोज़ बोलने का अभ्यास)")
            print("6. Return to Main Menu")

        elif language == "Marathi":
            print("1. Mirror Practice (आरशासमोर सराव)")
            print("2. Shadowing Practice (ऐकून पुन्हा बोलण्याचा सराव)")
            print("3. Pencil Practice (वाक्य वाचण्याचा सराव)")
            print("4. Record Yourself (स्वतःचे रेकॉर्डिंग करा)")
            print("5. Daily Speaking Practice (दररोज बोलण्याचा सराव)")
            print("6. Return to Main Menu")

        else:
            print("1. Mirror Practice")
            print("2. Shadowing Practice")
            print("3. Pencil Practice")
            print("4. Record Yourself")
            print("5. Daily Speaking Practice")
            print("6. Return to Main Menu")

        choice = input("Choose an exercise: ").strip()

        if choice == "1":
            if language == "Hindi":
                print("\nआईने के सामने एक मिनट बोलने का अभ्यास करें।")
                print("अपने चेहरे के भाव और बोलने के तरीके पर ध्यान दें.")
            elif language == "Marathi":
                print("\nआरशासमोर एक मिनिट बोलण्याचा सराव करा.")
                print("तुमच्या चेहऱ्यावरील हावभाव आणि बोलण्याकडे लक्ष द्या.")
            else:
                print("\nMirror Practice:")
                print("Speak in front of a mirror for one minute.")
                print("Notice your expressions and speaking style.")

            input("Press Enter to return...")

        elif choice == "2":
            if language == "Hindi":
                print("\nएक छोटा ऑडियो सुनें और वक्ता के शब्द दोहराएँ.")
                print("उच्चारण, गति और लय पर ध्यान दें.")
            elif language == "Marathi":
                print("\nछोटा ऑडिओ ऐका आणि वक्त्याचे शब्द पुन्हा बोला.")
                print("उच्चार, गती आणि लय यावर लक्ष द्या.")
            else:
                print("\nShadowing Practice:")
                print("Listen to a short speech or audio.")
                print("Repeat the speaker's words, rhythm and pronunciation.")

            input("Press Enter to return...")

        elif choice == "3":
            if language == "Hindi":
                print("\nपाँच वाक्य लिखें और उन्हें धीरे और स्पष्ट पढ़ें.")
                print("हर शब्द का सही उच्चारण करने पर ध्यान दें.")
            elif language == "Marathi":
                print("\nपाच वाक्य लिहा आणि ती हळू व स्पष्ट वाचा.")
                print("प्रत्येक शब्दाचा योग्य उच्चार करण्यावर लक्ष द्या.")
            else:
                print("\nPencil Practice:")
                print("Write five sentences about any topic.")
                print("Read them aloud slowly and clearly.")
                print("Focus on pronouncing every word.")

            input("Press Enter to return...")

        elif choice == "4":
            if language == "Hindi":
                print("\nएक मिनट बोलने की रिकॉर्डिंग करें.")
                print("रिकॉर्डिंग सुनें और स्पष्टता तथा गति सुधारें.")
            elif language == "Marathi":
                print("\nएक मिनिट बोलण्याचे रेकॉर्डिंग करा.")
                print("रेकॉर्डिंग ऐका आणि स्पष्टता व गती सुधारा.")
            else:
                print("\nRecord Yourself:")
                print("Record yourself speaking for one minute.")
                print("Listen and notice your clarity, pace and pauses.")

            input("Press Enter to return...")

        elif choice == "5":
            if language == "Hindi":
                print("\nरोज़ दस मिनट बोलने का अभ्यास करें.")
                print("नए शब्द सीखें और उन्हें वाक्यों में इस्तेमाल करें.")
            elif language == "Marathi":
                print("\nदररोज दहा मिनिटे बोलण्याचा सराव करा.")
                print("नवीन शब्द शिका आणि त्यांचा वाक्यांमध्ये वापर करा.")
            else:
                print("\nDaily Practice:")
                print("Practise speaking for ten minutes every day.")
                print("Learn new words and use them in sentences.")

            input("Press Enter to return...")

        elif choice == "6":
            break

        else:
            print("Invalid choice. Please select 1-6.")


# This function provides rule-based feedback on an answer
def fake_ai(answer, keywords, language):
    words = answer.lower().split()

    if len(words) < 3:
        if language == "Hindi":
            return "आपका उत्तर बहुत छोटा है। कुछ वाक्यों में समझाने का प्रयास करें."
        elif language == "Marathi":
            return "तुमचे उत्तर खूप लहान आहे. काही वाक्यांमध्ये समजावून सांगा."
        else:
            return "Your answer is too short. Try explaining your idea in a few sentences."

    if not any(keyword in answer.lower() for keyword in keywords):
        if language == "Hindi":
            return "आपका उत्तर प्रश्न से जुड़ा हुआ नहीं लग रहा है। संबंधित विचार या उदाहरण जोड़ें."
        elif language == "Marathi":
            return "तुमचे उत्तर प्रश्नाशी संबंधित वाटत नाही. संबंधित विचार किंवा उदाहरण जोडा."
        else:
            return "Your answer may not address the question. Try including relevant ideas or examples."

    if language == "Hindi":
        return "अच्छा प्रयास! आपने संबंधित विचार बताए हैं। एक उदाहरण जोड़ें और स्पष्ट बोलें."
    elif language == "Marathi":
        return "छान प्रयत्न! तुम्ही संबंधित विचार मांडले आहेत. एक उदाहरण जोडा आणि स्पष्ट बोला."
    else:
        return "Good attempt! Your answer includes relevant ideas. Try adding an example and speaking clearly."


# This function selects practice questions based on the chosen goal and language
def practice(goal, language):
    if goal == "interview":
        questions = [
            ("Tell me about yourself.",
             ["student", "learn", "interest", "school", "skill"]),
            ("What are your strengths?",
             ["strength", "hardworking", "creative", "patient", "team"]),
            ("Why should we select you?",
             ["skill", "learn", "responsible", "work", "team"]),
            ("How do you handle challenges?",
             ["problem", "solution", "calm", "learn", "plan"]),
            ("What are your future goals?",
             ["goal", "future", "learn", "career", "improve"])
        ]

    elif goal == "speaking":
        questions = [
            ("What makes a good speech?",
             ["clear", "message", "audience", "practice", "confidence"]),
            ("How can you overcome stage fear?",
             ["practice", "prepare", "confidence", "breathing", "calm"]),
            ("How do you keep an audience interested?",
             ["story", "example", "audience", "clear", "engage"]),
            ("Why is body language important?",
             ["gesture", "posture", "eye", "confidence", "expression"]),
            ("How can you improve your speaking?",
             ["practice", "speak", "feedback", "confidence", "learn"])
        ]

    else:
        questions = [
            ("What makes you feel confident?",
             ["practice", "prepare", "skill", "success", "learn"]),
            ("How do you deal with mistakes?",
             ["learn", "mistake", "improve", "practice", "try"]),
            ("How do you express your ideas?",
             ["idea", "explain", "clear", "listen", "speak"]),
            ("How can you improve communication?",
             ["listen", "speak", "practice", "clear", "feedback"]),
            ("How do you work with others?",
             ["team", "listen", "help", "respect", "cooperate"])
        ]

    if language == "Hindi":
        print("\nअभ्यास शुरू करें। प्रश्न का उत्तर दें या 'skip' लिखें.")
    elif language == "Marathi":
        print("\nसराव सुरू करा. प्रश्नाचे उत्तर द्या किंवा 'skip' लिहा.")
    else:
        print("\n===== PRACTICE SESSION =====")
        print("Answer the questions or type 'skip'.")

    for question, keywords in questions:
        while True:
            print("\nQuestion:", question)
            answer = input("Your answer: ").strip()

            if answer.lower() == "skip":
                if language == "Hindi":
                    print("प्रश्न छोड़ दिया गया.")
                elif language == "Marathi":
                    print("प्रश्न सोडला.")
                else:
                    print("Question skipped.")
                break

            if answer == "":
                if language == "Hindi":
                    print("खाली उत्तर दिया है। उत्तर दें या 'skip' लिखें.")
                elif language == "Marathi":
                    print("उत्तर रिकामे आहे. उत्तर द्या किंवा 'skip' लिहा.")
                else:
                    print("Empty answer. Please answer or type 'skip'.")
                continue

            # Try to generate feedback and handle any errors
            try:
                feedback = fake_ai(answer, keywords, language)
                print("Feedback:", feedback)

            except Exception:
                print("Sorry, something went wrong. Please try again.")

            break


# This function provides built-in answers to common communication questions
def ask_question(language):
    print("\n===== ASK CONFIDENCE BUILDER =====")

    if language == "Hindi":
        print("आत्मविश्वास, बोलने या इंटरव्यू से संबंधित प्रश्न पूछें.")
    elif language == "Marathi":
        print("आत्मविश्वास, बोलणे किंवा मुलाखतीशी संबंधित प्रश्न विचारा.")
    else:
        print("Ask a question about communication, speaking or interviews.")

    question = input("Your question: ").strip().lower()

    if question == "":
        print("Please enter a question.")
        return

    if "confidence" in question:
        if language == "Hindi":
            print("सलाह: नियमित अभ्यास करें, अपने विचार तैयार करें और स्पष्ट रूप से बोलें.")
        elif language == "Marathi":
            print("सल्ला: नियमित सराव करा, विचार तयार करा आणि स्पष्ट बोला.")
        else:
            print("Advice: Practise regularly, prepare your thoughts and communicate clearly.")

    elif "interview" in question:
        if language == "Hindi":
            print("सलाह: तैयारी करें, सामान्य प्रश्नों का अभ्यास करें और उदाहरण दें.")
        elif language == "Marathi":
            print("सल्ला: तयारी करा, सामान्य प्रश्नांचा सराव करा आणि उदाहरणे द्या.")
        else:
            print("Advice: Prepare, practise common questions and give examples.")

    elif "pronunciation" in question or "pronounce" in question:
        if language == "Hindi":
            print("सलाह: शब्दों को ध्यान से सुनें, धीरे दोहराएँ और पढ़ने का अभ्यास करें.")
        elif language == "Marathi":
            print("सल्ला: शब्द काळजीपूर्वक ऐका, हळू पुन्हा बोला आणि वाचनाचा सराव करा.")
        else:
            print("Advice: Listen carefully, repeat slowly and practise reading aloud.")

    elif "nervous" in question or "fear" in question:
        if language == "Hindi":
            print("सलाह: पहले से तैयारी करें, धीरे बोलें और अपने विचार व्यवस्थित करें.")
        elif language == "Marathi":
            print("सल्ला: आधी तयारी करा, हळू बोला आणि विचार व्यवस्थित करा.")
        else:
            print("Advice: Prepare in advance, practise slowly and organise your thoughts.")

    elif "english" in question or "language" in question:
        if language == "Hindi":
            print("सलाह: छोटे लेख पढ़ें, नए शब्द सीखें, सुनें और रोज़ बोलें.")
        elif language == "Marathi":
            print("सल्ला: छोटे लेख वाचा, नवीन शब्द शिका, ऐका आणि दररोज बोला.")
        else:
            print("Advice: Read short passages, learn words, listen and practise speaking.")

    elif "body language" in question or "posture" in question:
        if language == "Hindi":
            print("सलाह: आरामदायक मुद्रा रखें, स्वाभाविक हावभाव करें और सहज नजर संपर्क रखें.")
        elif language == "Marathi":
            print("सल्ला: आरामदायी स्थिती ठेवा, नैसर्गिक हावभाव करा आणि सहज नजर संपर्क ठेवा.")
        else:
            print("Advice: Keep a comfortable posture, use natural gestures and comfortable eye contact.")

    elif "practice" in question or "practise" in question:
        if language == "Hindi":
            print("सलाह: आईने के सामने अभ्यास करें, ऑडियो दोहराएँ और अपनी रिकॉर्डिंग सुनें.")
        elif language == "Marathi":
            print("सल्ला: आरशासमोर सराव करा, ऑडिओ पुन्हा बोला आणि रेकॉर्डिंग ऐका.")
        else:
            print("Advice: Use mirror practice, shadowing, recording and daily speaking exercises.")

    elif "improve" in question or "communication" in question:
        if language == "Hindi":
            print("सलाह: ध्यान से सुनें, विचार व्यवस्थित करें, स्पष्ट बोलें और नियमित अभ्यास करें.")
        elif language == "Marathi":
            print("सल्ला: काळजीपूर्वक ऐका, विचार व्यवस्थित करा, स्पष्ट बोला आणि नियमित सराव करा.")
        else:
            print("Advice: Listen carefully, organise ideas, speak clearly and practise regularly.")

    else:
        if language == "Hindi":
            print("मेरे पास सीमित उत्तर हैं। आत्मविश्वास, इंटरव्यू, उच्चारण, अंग्रेज़ी या अभ्यास के बारे में पूछें.")
        elif language == "Marathi":
            print("माझ्याकडे मर्यादित उत्तरे आहेत. आत्मविश्वास, मुलाखत, उच्चार, इंग्रजी किंवा सरावाबद्दल विचारा.")
        else:
            print("I have limited built-in answers. Try asking about confidence, interviews,")
            print("pronunciation, nervousness, English, body language or practice.")


# This function manages the application's main menu
def main():
    welcome()

    goal = choose_goal()
    language = choose_language()

    while True:
        print("\n========== MAIN MENU ==========")

        if language == "Hindi":
            print("1. प्रश्न अभ्यास")
            print("2. संचार अभ्यास")
            print("3. प्रश्न पूछें")
            print("4. लक्ष्य बदलें")
            print("5. भाषा बदलें")
            print("6. बाहर निकलें")

        elif language == "Marathi":
            print("1. प्रश्न सराव")
            print("2. संवाद सराव")
            print("3. प्रश्न विचारा")
            print("4. ध्येय बदला")
            print("5. भाषा बदला")
            print("6. बाहेर पडा")

        else:
            print("1. Start question practice")
            print("2. Communication exercises")
            print("3. Ask a communication question")
            print("4. Change my practice goal")
            print("5. Change language")
            print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            practice(goal, language)

        elif choice == "2":
            practical_tips(language)

        elif choice == "3":
            ask_question(language)

        elif choice == "4":
            goal = choose_goal()

        elif choice == "5":
            language = choose_language()
            print("Language changed to:", language)

        elif choice == "6":
            print("Thank you for practising!")
            print("Keep learning and communicating confidently.")
            break

        else:
            print("Invalid choice. Please select 1-6.")


# This command starts the application
main()