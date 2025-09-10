#!/usr/bin/env python3
"""
Email Processor for Airdrop Checker
Bu script email listelerini işler ve optimize eder.
"""

import re
import os
from typing import List, Set

def validate_email(email: str) -> bool:
    """Email adresinin geçerli olup olmadığını kontrol eder."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def clean_email(email: str) -> str:
    """Email adresini temizler ve normalize eder."""
    return email.strip().lower()

def process_email_file(input_file: str, output_file: str = None) -> dict:
    """
    Email dosyasını işler ve temizler.
    
    Args:
        input_file: Giriş dosyası yolu
        output_file: Çıkış dosyası yolu (opsiyonel)
    
    Returns:
        dict: İşlem istatistikleri
    """
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Dosya bulunamadı: {input_file}")
    
    # Email'leri oku
    with open(input_file, 'r', encoding='utf-8') as f:
        raw_emails = f.readlines()
    
    # İstatistikler
    stats = {
        'total_lines': len(raw_emails),
        'valid_emails': 0,
        'invalid_emails': 0,
        'duplicate_emails': 0,
        'unique_emails': 0
    }
    
    # Email'leri işle
    valid_emails = []
    seen_emails = set()
    
    for line in raw_emails:
        email = clean_email(line)
        
        if not email:
            continue
            
        if not validate_email(email):
            stats['invalid_emails'] += 1
            continue
            
        if email in seen_emails:
            stats['duplicate_emails'] += 1
            continue
            
        valid_emails.append(email)
        seen_emails.add(email)
        stats['valid_emails'] += 1
    
    stats['unique_emails'] = len(valid_emails)
    
    # Çıkış dosyasına yaz
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            for email in valid_emails:
                f.write(email + '\n')
    
    return stats

def create_sample_emails(count: int = 100) -> List[str]:
    """Örnek email listesi oluşturur."""
    domains = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'example.com']
    emails = []
    
    for i in range(count):
        username = f"user{i+1}"
        domain = domains[i % len(domains)]
        email = f"{username}@{domain}"
        emails.append(email)
    
    return emails

def main():
    """Ana fonksiyon."""
    print("🚀 Airdrop Checker Email Processor")
    print("=" * 40)
    
    # Mevcut emails.txt dosyasını kontrol et
    if os.path.exists('emails.txt'):
        print("📧 Mevcut emails.txt dosyası işleniyor...")
        try:
            stats = process_email_file('emails.txt', 'emails_processed.txt')
            
            print(f"📊 İşlem İstatistikleri:")
            print(f"   Toplam satır: {stats['total_lines']}")
            print(f"   Geçerli email: {stats['valid_emails']}")
            print(f"   Geçersiz email: {stats['invalid_emails']}")
            print(f"   Tekrarlanan email: {stats['duplicate_emails']}")
            print(f"   Benzersiz email: {stats['unique_emails']}")
            
            if stats['unique_emails'] > 0:
                print(f"✅ İşlem tamamlandı! {stats['unique_emails']} email hazır.")
            else:
                print("⚠️ Hiç geçerli email bulunamadı.")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
    else:
        print("📝 Örnek email dosyası oluşturuluyor...")
        sample_emails = create_sample_emails(50)
        
        with open('emails.txt', 'w', encoding='utf-8') as f:
            for email in sample_emails:
                f.write(email + '\n')
        
        print(f"✅ {len(sample_emails)} örnek email oluşturuldu.")
    
    print("\n💡 Kullanım:")
    print("   1. Kendi email listelerinizi 'emails.txt' dosyasına ekleyin")
    print("   2. Bu scripti çalıştırarak verileri optimize edin")
    print("   3. index.html dosyasını tarayıcıda açın")

if __name__ == "__main__":
    main()


