# In[ ]:


# -*- coding: utf-8 -*-
# string_utils/palindrome.py

def is_palindrome(s):
    """Check if a string is palindrome (case-insensitive)."""
    s = s.replace(" ", "").lower()
    return s == s[::-1]
