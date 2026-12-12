import os
import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

MODEL_ID = "gemini-embedding-001"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_FILE = os.path.join(BASE_DIR, "faq_embeddings.npy")

FAQS = [
    {
        "category": "Account",
        "question": "How can I reset my forgotten password?",
        "answer": "Visit the CloudSwift password reset portal, enter your work email, and follow the reset link.",
    },
    {
        "category": "Account",
        "question": "What should I do if my account is locked?",
        "answer": "Wait for the temporary lock period to end or contact IT support to verify your identity and unlock access.",
    },
    {
        "category": "Account",
        "question": "How do I enable two-factor authentication?",
        "answer": "Open account security settings, choose two-factor authentication, and connect an authenticator app.",
    },
    {
        "category": "VPN",
        "question": "How can I connect to the company VPN?",
        "answer": "Install the approved VPN client, sign in with your company credentials, and connect to the CloudSwift VPN.",
    },
    {
        "category": "VPN",
        "question": "Why are my VPN credentials not working?",
        "answer": "Check your username, password, and active account status, then contact IT support if login still fails.",
    },
    {
        "category": "Network",
        "question": "Why is my internet connection very slow?",
        "answer": "Restart your network device or router, close heavy downloads, and contact network support if slowness persists.",
    },
    {
        "category": "Network",
        "question": "How do I connect my laptop to office Wi-Fi?",
        "answer": "Select the official CloudSwift Wi-Fi network and sign in with your authorized network credentials.",
    },
    {
        "category": "Server",
        "question": "What should I do when a cloud server is down?",
        "answer": "Check the CloudSwift service status page, report the outage to IT support, and wait for infrastructure recovery.",
    },
    {
        "category": "Server",
        "question": "How can I request access to a cloud server?",
        "answer": "Submit a server access request in the IT service desk with your role details and business justification.",
    },
    {
        "category": "Email",
        "question": "Why am I unable to send or receive emails?",
        "answer": "Check your internet connection, verify mailbox storage and mail client settings, or contact email support.",
    },
    {
        "category": "Email",
        "question": "How can I recover my company email password?",
        "answer": "Use the company password recovery portal or ask IT support to reset your email credentials.",
    },
    {
        "category": "Software",
        "question": "What should I do if a company application keeps crashing?",
        "answer": "Restart the app and your computer, install available updates, and report error details to software support.",
    },
    {
        "category": "Software",
        "question": "How can I request installation of new software?",
        "answer": "Submit a software installation request through the IT service desk for review and approval.",
    },
    {
        "category": "Hardware",
        "question": "Why is my office printer not printing?",
        "answer": "Check printer power, paper and toner levels, network connection, and print queue, then call hardware support.",
    },
    {
        "category": "Hardware",
        "question": "Why is my laptop overheating?",
        "answer": "Close unused applications, keep air vents clear on a hard surface, and contact hardware support if it keeps overheating.",
    },
    {
        "category": "Security",
        "question": "What should I do if I receive a suspicious email?",
        "answer": "Do not click links or download attachments; report the suspicious email to the CloudSwift security team.",
    },
    {
        "category": "Security",
        "question": "What should I do if my computer shows a malware warning?",
        "answer": "Stop opening files, disconnect from the network if policy directs, and contact security immediately.",
    },
    {
        "category": "Billing",
        "question": "How can I get a copy of my CloudSwift invoice?",
        "answer": "Log in to the billing portal, open Invoices, choose the billing period, and download the invoice.",
    },
    {
        "category": "Billing",
        "question": "Why was my service payment declined?",
        "answer": "Verify your payment method, card details, available balance, and bank limits, or contact billing support.",
    },
    {
        "category": "Support",
        "question": "How can I raise a technical support ticket?",
        "answer": "Open the CloudSwift IT service desk, select create ticket, describe your issue, and submit.",
    },
]

SAMPLE_QUESTIONS = [
    "I forgot my login and can't get into my account",
    "I'm working from home today and can't reach the private network",
    "All company cloud apps seem offline—is there an outage?",
    "The payment card didn't go through for our subscription",
    "Someone sent a strange link asking me to sign in—is it safe?",
    "My laptop fan is loud and the bottom feels super hot",
]


def get_faq_embeddings(faqs: list[dict]) -> np.ndarray:
    if os.path.exists(CACHE_FILE):
        cached = np.load(CACHE_FILE)
        if cached.shape[0] == len(faqs):
            print(f"Loaded {len(faqs)} cached FAQ embeddings.")
            return cached

    texts = [
        f"Category: {item['category']}\nQuestion: {item['question']}\nAnswer: {item['answer']}"
        for item in faqs
    ]
    response = client.models.embed_content(
        model=MODEL_ID,
        contents=texts,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT"),
    )
    vectors = np.array([emb.values for emb in response.embeddings], dtype=np.float32)
    np.save(CACHE_FILE, vectors)
    print(f"Generated {vectors.shape[0]} embeddings (dimension={vectors.shape[1]}).")
    return vectors


def embed_query(question: str) -> np.ndarray:
    response = client.models.embed_content(
        model=MODEL_ID,
        contents=question,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY"),
    )
    return np.array(response.embeddings[0].values, dtype=np.float32)


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    denom = float(np.linalg.norm(a) * np.linalg.norm(b))
    if denom == 0.0:
        return 0.0
    return float(np.dot(a, b) / denom)


def top_k_matches(question: str, faqs: list[dict], faq_vectors: np.ndarray, k: int = 3) -> list[tuple[float, dict]]:
    q_vec = embed_query(question)
    scored = [(cosine_similarity(q_vec, faq_vectors[i]), faqs[i]) for i in range(len(faqs))]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return scored[:k]


def print_results(question: str, matches: list[tuple[float, dict]]) -> None:
    print("\n" + "=" * 72)
    print(f"Question: {question}")
    print("=" * 72)
    for rank, (score, faq) in enumerate(matches, start=1):
        print(f"  {rank}. Score: {score:.4f} | [{faq['category']}] {faq['question']}")
        print(f"     Answer: {faq['answer']}")


def main() -> None:
    faq_vectors = get_faq_embeddings(FAQS)
    for question in SAMPLE_QUESTIONS:
        matches = top_k_matches(question, FAQS, faq_vectors, k=3)
        print_results(question, matches)


if __name__ == "__main__":
    main()