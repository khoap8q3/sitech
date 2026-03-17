import pandas as pd
from collections import Counter
import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from textblob import TextBlob
from gensim import corpora, models
from gensim.models import CoherenceModel
import matplotlib.pyplot as plt

# Your preprocess function (no changes)
stop_words = set(stopwords.words('english'))
custom_stopwords = {'company', 'SiTech', 'thing', 'sitech', 'Sitech', 'could', 'would', 'done', 'might', 'told', 'clear', 'much', 'really', 'like', 'think', 'probably', 'felt', 'made', 'take','never', 'within'}
lemmatizer = WordNetLemmatizer()

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)  # keep only letters/spaces
    tokens = text.split()
    tokens = [lemmatizer.lemmatize(t) for t in tokens if t not in stop_words and t not in custom_stopwords and len(t) > 3]
    return tokens

def get_dominant_topic(lda_model, bow):
    topics = lda_model.get_document_topics(bow)
    return max(topics, key=lambda x: x[1])[0]  # topic with highest probability

if __name__ == '__main__':
    # Load data
    file_path = 'NG_ROA_Case Study_Survey Data.xlsx'
    sheet_name = 'SiTech Exit Survey Data - 2019'
    df = pd.read_excel(file_path, sheet_name=sheet_name, header=1)
    #filter on engineering
    filtered_df = df[df['Function '] == 'Engineering and Sciences']
    filtered_df.info()

    column_name = 'Dept'
    occurence_counts = filtered_df[column_name].value_counts()
    print(occurence_counts)

    responses = filtered_df['What could SciTech have done to convince you to stay?'].dropna()
    responses = responses[responses.str.strip() != '']  # exclude blank strings

    # Multiprocessing for preprocessing
    from multiprocessing import Pool

    with Pool() as pool:
        texts = pool.map(preprocess, responses)

    # Word frequency
    all_words = [word for text in texts for word in text]
    word_counts = Counter(all_words)
    print("Top words:")
    for word, count in word_counts.most_common(10):
        print(f"{word}: {count}")

    # Sentiment analysis
    positive = neutral = negative = 0
    for response in responses:
        sentiment = TextBlob(response).sentiment
        if sentiment.polarity > 0.1:
            positive += 1
        elif sentiment.polarity < -0.1:
            negative += 1
        else:
            neutral += 1

    print("-----------------------------------------------------")
    print("SENTIMENTAL ANALYSIS")
    print(f"Positive responses: {positive}")
    print(f"Neutral responses: {neutral}")
    print(f"Negative responses: {negative}")
    print("-----------------------------------------------------")

    # Plot sentiment counts
    labels = ['Positive', 'Neutral', 'Negative']
    counts = [positive, neutral, negative]

    plt.bar(labels, counts, color=['green', 'gray', 'red'])
    plt.title('Sentiment Analysis Counts')
    plt.ylabel('Number of Responses')
    plt.show()

    print("Starting LDA topic modeling...")
    # LDA Topic modeling
    dictionary = corpora.Dictionary(texts)
    dictionary.filter_extremes(no_below=5, no_above=0.5)
    corpus = [dictionary.doc2bow(text) for text in texts]

    coherence_values = []
    for num_topics in range(1, 6):
        model = models.LdaModel(corpus, num_topics=num_topics, id2word=dictionary, passes=20)
        coherence = CoherenceModel(model=model, texts=texts, dictionary=dictionary, coherence='c_v').get_coherence()
        coherence_values.append((num_topics, coherence))

    best_num_topics = max(coherence_values, key=lambda x: x[1])[0]
    print("-----------------------------------------------------")
    print(f"Best number of topics (column AI): {best_num_topics}")

    num_topics = 5
    lda_model = models.LdaModel(corpus, num_topics=num_topics, id2word=dictionary, passes=50, random_state=42)

    for i, topic in lda_model.print_topics(num_words=6):
        print(f"Topic {i+1}: {topic}")
    print("-----------------------------------------------------")

    dominant_topics = [get_dominant_topic(lda_model, bow) for bow in corpus]
    print("-----------------------------------------------------")
    print("Dominant topic to each response (column AI):")
    print(dominant_topics)

    topic_counts = Counter(dominant_topics)
    total_docs = len(dominant_topics)
    topic_percentages = {topic: (count / total_docs) * 100 for topic, count in topic_counts.items()}

    import pandas as pd
    df_topics = pd.DataFrame(list(topic_percentages.items()), columns=['Topic', 'Percentage']).sort_values('Percentage', ascending=False)
    print(df_topics)

    print("-----------------------------------------------------")
     # Create word cloud for top 50 words in topic
    from wordcloud import WordCloud

    # Generate wordcloud for each topic
    for t in range(lda_model.num_topics):
        plt.figure()
    
        # Get top words for topic t
        plt.imshow(WordCloud(background_color="white").fit_words(dict(lda_model.show_topic(t, 200))), 
                   interpolation="bilinear")
        plt.axis("off")
        plt.title("Topic #" + str(t))
        plt.show()

    # Forecast example
    last_year_resignation_rate = 0.04   
    last_year_headcount = 4878           
    expected_growth_rate = 0.11         

    next_year_headcount = last_year_headcount * (1 + expected_growth_rate)
    next_year_resignations = next_year_headcount * last_year_resignation_rate
    next_year_resignation_rate = next_year_resignations / next_year_headcount

    print(f"Forecasted resignation rate (2019): {next_year_resignation_rate:.2%}")