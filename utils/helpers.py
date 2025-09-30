#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import hashlib
import time
import logging
from datetime import datetime

class Helpers:
    @staticmethod
    def setup_logging():
        """إعداد نظام التسجيل"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('logs/app.log'),
                logging.StreamHandler()
            ]
        )
    
    @staticmethod
    def get_device_id():
        """الحصول على معرف فريد للجهاز"""
        try:
            system_info = str(os.uname()) + os.getenv('USER', '')
            return hashlib.md5(system_info.encode()).hexdigest()[:8]
        except:
            return 'unknown'
    
    @staticmethod
    def ensure_directories():
        """التأكد من وجود المجلدات الضرورية"""
        directories = ['logs', 'data', 'temp']
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
    
    @staticmethod
    def is_valid_email(email):
        """التحقق من صحة الإيميل"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
