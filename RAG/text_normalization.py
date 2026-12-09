import re
import string
import emoji
import contractions
from textblob import TextBlob



class TextCleaner:

    def __init__(self, text):
        self.text = text

    # 1. Convert text to lowercase
    def method1(self):
        self.text = self.text.lower().strip()

    # 2. Remove extra spaces
    def method2(self):
        self.text = re.sub(r"\s+", " ", self.text).strip()

    # 3. Remove special characters except .
    def method3(self):
        self.text = re.sub(r"[^a-zA-Z0-9 .]", "", self.text)

    # 4. Remove URLs
    def method4(self):
        self.text = re.sub(
            r"https?://\S+|www\.\S+",
            "",
            self.text
        )

    # 5. Remove HTML tags
    def method5(self):
        self.text = re.sub(r"<[^>]+>", " ", self.text)

    # 6. Remove duplicate sentences / paragraphs
    def method6(self):
        data_split = re.split(r"\n\n", self.text)

        updated_data = []

        for data in data_split:
            if data not in updated_data:
                updated_data.append(data)

        self.text = " ".join(updated_data)

    # 7. Remove emojis
    def method7(self):
        self.text = emoji.replace_emoji(self.text, "")

    # 8. Expand contractions
    def method8(self):
        self.text = contractions.fix(self.text)

    # 9. Correct spelling mistakes
    def method9(self):
        text = TextBlob(self.text)
        self.text = str(text.correct())

    # 10. Remove punctuation
    def method10(self):
        punc = string.punctuation
        self.text = re.sub(f"[{re.escape(punc)}]", "", self.text)

    # 11. Return final cleaned text
    def get_cleaned_text(self):

        self.method1()
        self.method2()
        self.method3()
        self.method4()
        self.method5()
        self.method6()
        self.method7()
        self.method8()
        self.method9()
        self.method10()

        return self.text