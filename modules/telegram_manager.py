#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import requests
import json
import logging
from config import Config

class TelegramManager:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.config = Config
    
    def send_message(self, text):
        """إرسال رسالة نصية"""
        if not self.config.validate_telegram_config():
            self.logger.error("Telegram configuration is invalid")
            return False
        
        try:
            url = f"https://api.telegram.org/bot{self.config.TELEGRAM_BOT_TOKEN}/sendMessage"
            payload = {
                'chat_id': self.config.TELEGRAM_CHAT_ID,
                'text': text,
                'parse_mode': 'HTML'
            }
            
            response = requests.post(url, json=payload, timeout=10)
            if response.status_code == 200:
                self.logger.info("Message sent to Telegram successfully")
                return True
            else:
                self.logger.error(f"Failed to send message: {response.text}")
                return False
                
        except Exception as e:
            self.logger.error(f"Telegram API error: {e}")
            return False
    
    def send_report(self, harvest_data):
        """إرسال تقرير الجمع"""
        if not harvest_data['emails']:
            return self.send_message("📭 No emails found in the last scan")
        
        message = f"""
📧 <b>Email Harvest Report</b>

📊 <b>Statistics:</b>
• Total Emails: {harvest_data['total_found']}
• Scan Time: {harvest_data['scan_time']}
• Unique Domains: {len(set(email['email'].split('@')[1] for email in harvest_data['emails']))}

📋 <b>Sample Emails:</b>
{chr(10).join(f"• {email['email']}" for email in harvest_data['emails'][:10])}

{'...' if len(harvest_data['emails']) > 10 else ''}
"""
        return self.send_message(message)
