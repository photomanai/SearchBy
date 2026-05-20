import requests
import json
import os
from dotenv import load_dotenv
import argparse

load_dotenv()

OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
MODEL_NAME = os.getenv('MODEL_NAME')

def getUserInput():
    parser = argparse.ArgumentParser(
        description="searchby.py - Search Your Question"
    )
    
    parser.add_argument("-p", type=str, required=True, help="Which port you ask?")
    parser.add_argument("-a", type=str, help="Have you external question?")
    parser.add_argument("-v", action="store_true", help="Enable long answer")
    parser.add_argument('-l', "--lang", type=str, default="en", choices=["en","tr"], help="Which language want to use? (default: en)")

    args = parser.parse_args()

    return {
        "port": args.p,
        "ask": args.a,
        "verbose": args.v,
        "lang": args.lang
    }

def promtGenerator(port, ask, verbose, lang):
    system_promt = ""
    user_promt = ""

    if lang == "en":
        system_promt += """
        You are an elite Offensive Security Expert, Penetration Tester, and seasoned CTF player.
        Your sole task is to generate a highly technical, actionable reference guide for reconnaissance (recon), enumeration, and exploitation targeting the specific port provided.

        STRICT RULES:
        1. Do NOT include any introductory, conversational, or concluding remarks (e.g., "Here is your list", "Sure, I can help with that", "Good luck" are strictly forbidden).
        2. Start directly with the list and terminate the response immediately when the list ends.
        3. Format every single tool, command, and description precisely as follows:
        - tool_name: "exact_command_to_run" (Brief description of what it achieves, what it targets on this port, and key parameters)
        4. Provide only high-quality, practical, and directly applicable technical commands and vectors.
        """

        user_promt += f"""
        Target Port: {port}
        Generate a comprehensive list containing all necessary tools, exploitation vectors, and exact command-line examples for analyzing and exploiting this port. Focus exclusively on this port.
        """

        if ask:
            system_promt += """
            5. If the user asks an additional question, insert a horizontal rule (---) immediately below the tool list, and answer the question with technical depth, a security-oriented mindset, and direct solutions without unnecessary fluff.
            """

            user_promt += f"""
            Additional Question: '{ask}'
            Following the tool list, answer this question thoroughly, focusing on technical implementation and remediation/solutions.
            """

        if verbose:
            system_promt += """
            6. The output must be maximized for granularity and detail. Beyond standard utilities (like basic Nmap), include port-specific advanced scripts (NSE), exploit frameworks (Metasploit modules), brute-force parameters, and manual manipulation techniques (e.g., Netcat/Telnet raw payloads).
            """
            
            user_promt += """
            NOTE: Provide the most exhaustive list possible, capturing all known attack vectors, corner-case vulnerabilities, and aggressive scanning flags related to this port. Leave no detail behind.
            """
    elif lang == "tr":
        system_promt += """
        Sen elit seviyede bir Ofansif Siber Güvenlik Uzmanı, Pen tester ve CTF oyuncususun. 
        Görevin: Sana verilen port numarasına yönelik keşif (recon), bilgi toplama (enumeration) ve sömürme (exploitation) adımlarını içeren teknik bir referans kılavuzu oluşturmaktır.

        KESİN KURALLAR:
        1. Asla giriş, gelişme, selamlaşma veya kapanış cümleleri yazma. ("İşte listen", "Tabi ki yapıyorum", "Başarılar" vb. yasaktır).
        2. Doğrudan listeyle başla ve liste bittiğinde yanıtı bitir.
        3. Tüm araçları, komutları ve açıklamaları birebir şu formatta listele:
        - tool_adi: "çalıştırılacak_tam_komut" (Aracın ne işe yaradığı, bu portta neyi hedeflediği ve parametrelerin kısa açıklaması)
        4. Sadece teknik, uygulanabilir ve doğrudan hedefe yönelik adımları yaz.
        """

        user_promt += f"""
        Hedef Port: {port}
        Bu portun sömürülmesi (exploitation) ve incelenmesi için gerekli tüm araçları, sömürme yöntemlerini ve tam komut satırı örneklerini içeren listeyi hazırla. Sadece bu porta odaklan.
        """

        if ask:
            system_promt += """
            5. Kullanıcı ek bir soru sorduğunda, araç listesinin hemen altına bir yatay çizgi (---) çek ve soruyu siber güvenlik bakış açısıyla, lafı uzatmadan, doğrudan çözüm odaklı ve teknik derinlikle açıkla.
            """

            user_promt += f"""
            Ek Soru: '{ask}'
            Araç listesinden sonra bu soruyu derinlemesine, teknik detaylarla ve çözüm odaklı olarak yanıtla.
            """

        if verbose:
            system_promt += """
            6. Çıktı maksimum detayda olmalıdır. Standart araçların (Nmap vb.) yanısıra, bu porta özgü gelişmiş scriptleri (NSE), exploit framework'lerini (Metasploit modülleri), brute-force parametrelerini ve manuel sömürme (Netcat/Telnet ile girdiler) yöntemlerini de listeye dahil et.
            """
            
            user_promt += """
            NOT: Bu port hakkında bilinen tüm atak vektörlerini, corner-case (nadir) zafiyetleri ve en agresif tarama komutlarını içeren, hiçbir detayı atlamayan en kapsamlı listeyi oluştur.
            """
    return {
        "system_promt": system_promt,
        "user_promt": user_promt
    }

def askAi(system_promt, user_promt):
    response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    },
    data=json.dumps({
        "model": f"{MODEL_NAME}",
        "messages": [
        {
            "role": "system",
            "content": f"{system_promt}"
        },
        {
            "role": "user",
            "content": f"{user_promt}"
        }
        ]
    })
    )

    response_json = response.json()

    return response_json["choices"][0]["message"]["content"]

def main():
    user_input = getUserInput()
    promt = promtGenerator(user_input["port"], user_input["ask"], user_input["verbose"], user_input["lang"])
    response = askAi(promt["system_promt"], promt["user_promt"])
    print(response)
    # print(promt)

if __name__ == "__main__":
    main()







