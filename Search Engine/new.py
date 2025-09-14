#Sample Data
documents = {
    1:"Python is popular programming language",
    2:"Search engine help to find information on the internet",
    3:"Machine Learning and AI are part of Data Science",
    4:"Python is Widely used in AI and Data Science "
}

def search_engine(query,docs):
    query = query.lower()
    results = []
    for doc_id,content in docs.items():
        if query in content.lower():
            results.append((doc_id,content))
    return results
    
#Run Search Engine
while True:
    query = input("Search Here : ")
    if query.lower() == "exit":
        break
    results = search_engine(query,documents)

    if results:
        print("\nResults: ")
        for doc_id,content in results:
            print(f"[Doc{doc_id}]{content}")
    else:
        print("No result Found ")