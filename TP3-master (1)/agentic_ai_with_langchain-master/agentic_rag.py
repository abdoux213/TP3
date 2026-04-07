from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from dotenv.ipython import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_core.tools import tool
from langchain.messages import HumanMessage
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_core.tools import create_retriever_tool

load_dotenv(override=True)

texts = [
    "Je m'appelle Abderrahmane Elidrissi, j'ai 21 ans et je suis étudiant en informatique.",
    "Je suis actuellement stagiaire en Data & IA, où je travaille sur l’analyse de données et la mise en place de modèles de machine learning.",
    "Je me spécialise dans le traitement des données avec Python, notamment avec les bibliothèques Pandas, NumPy et Scikit-learn.",
    "Je développe des modèles prédictifs pour des cas d’usage comme la prévision des ventes et la détection d’anomalies.",
    "Je travaille également sur des projets de Deep Learning avec TensorFlow et PyTorch pour la classification d’images.",
    "J’utilise des techniques de data preprocessing et feature engineering pour améliorer les performances des modèles.",
    "Je mets en place des pipelines de données et des workflows automatisés avec des outils comme Airflow.",
    "Je m’intéresse aussi au NLP (Natural Language Processing) pour l’analyse de texte et les chatbots intelligents.",
    "Dans le cadre de mon stage, j’utilise SQL et des bases de données NoSQL pour manipuler de grands volumes de données.",
    "Je maîtrise la visualisation de données avec Power BI et Matplotlib pour faciliter la prise de décision."
]

embedding_model = OpenAIEmbeddings()
vectorstore = Chroma.from_texts(
    chunks= texts,
    collection_name="cv_tformation",
    embedding=embedding_model

)
retriever= vector_store.as_retriever()

retriever_tool = create_retriever_tool(

    retriever=retriever,
    name="cv_tool",
    description="get information about me ",

)    

@tool
def get_employee_info(name: str) :
    """
    Get information about a given employee (name, salary, seniority)
    """
    print("get_employee_info tool invoked")
   
    return {"name": name, "salary": "12000", "seniority": "5"}
@tool
def send_email(email:str, subject:str, content:str):
    """
    Send an email with subject and content
    """
    
    print(f"sending email to {email}, subject :{subject},content :{content}")
    return f"Email succesfully sent to {email} with subject {subject} and content {content}"

llm=ChatOpenAI(model="gpt-4o", temperature=0)
agent = create_agent(
    model=llm,
    tools=[get_employee_info, send_email,retriever_tool],
    system_prompt="answer to user query using provided tools"
)
#resp=agent.invoke(
# input={"messages": [HumanMessage("c'est quoi le salaire de John Doe ?")]})
#print(resp['messages'][-1].content)