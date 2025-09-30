#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import json
import logging
from datetime import datetime

class EmailHarvester:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.harvested_data = {
            'emails': [],
            'scan_time': None,
            'total_found': 0
        }
    
    def extract_emails(self, text):
        """استخراج الإيميلات من النص"""
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return re.findall(pattern, text)
    
    def scan_file(self, file_path):
        """مسح ملف واحد للعثور على الإيميلات"""
        emails_found = []
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read(50000)  # قراءة أول 50KB
                emails = self.extract_emails(content)
                for email in emails:
                    emails_found.append({
                        'email': email,
                        'source_file': file_path,
                        'timestamp': datetime.now().isoformat()
                    })
        except Exception as e:
            self.logger.debug(f"Failed to scan {file_path}: {e}")
        
        return emails_found
    
    def scan_directory(self, directory_path):
        """مسح مجلد كامل"""
        all_emails = []
        
        if not os.path.exists(directory_path):
            return all_emails
        
        try:
            for root, dirs, files in os.walk(directory_path):
                for file in files:
                    if file.endswith(('.txt', '.log', '.csv', '.xml', '.json', '.html')):
                        file_path = os.path.join(root, file)
                        emails = self.scan_file(file_path)
                        all_emails.extend(emails)
                        
                        # إيقاف إذا وصلنا للحد الأقصى
                        if len(all_emails) >= 1000:
                            break
                
                if len(all_emails) >= 1000:
                    break
                    
        except Exception as e:
            self.logger.error(f"Error scanning directory {directory_path}: {e}")
        
        return all_emails
    
    def start_harvest(self, directories):
        """بدء عملية الجمع"""
        self.logger.info("Starting email harvest...")
        
        all_emails = []
        for directory in directories:
            if os.path.exists(directory):
                emails = self.scan_directory(directory)
                all_emails.extend(emails)
                self.logger.info(f"Scanned {directory}: found {len(emails)} emails")
        
        self.harvested_data = {
            'emails': all_emails,
            'scan_time': datetime.now().isoformat(),
            'total_found': len(all_emails)
        }
        
        self.logger.info(f"Harvest completed: {len(all_emails)} emails found")
        return self.harvested_data
