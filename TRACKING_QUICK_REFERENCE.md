# 🚀 COMPLAINT TRACKING - QUICK REFERENCE

## What Changed?

### ❌ BEFORE
- Accepted any input (even "c")
- Showed random status
- No real database lookup

### ✅ AFTER  
- Validates Secret Key properly
- Shows real status from database
- Proper error messages

---

## Validation Rules

| Rule | Check | Min-Max | Example |
|------|-------|---------|---------|
| 1 | Not Empty | - | ❌ "" |
| 2 | Length | 3-50 chars | ❌ "c" ✅ "CYB-X2A1" |
| 3 | Format | Letters, Numbers, `-`, `_` | ❌ "CYB@X2A1" |
| 4 | Database | Must exist in DB | ❌ "INVALID" ✅ "CYB-X2A1" |

---

## Test Input Examples

### ❌ Will be REJECTED

```
Input           Reason
───────────────────────────────────────
(empty)         Empty input
c               Too short
ab              Too short
CYB X2A1        Contains space
CYB@X2A1        Contains @ symbol
CYB#X2A1        Contains # symbol
INVALID123      Not in database
x51yZ...long    Too long (>50 chars)
```

### ✅ Will be ACCEPTED (if in database)

```
Input           Type
───────────────────────────────────────
CYB-X2A1        Valid (found in DB)
CYB_12345       Valid (found in DB)
COMPLAINT001    Valid (found in DB)
cyber-case-123  Valid (found in DB)
```

---

## Error Messages

### 1️⃣ Empty Input
```
❌ Error: "Please enter your Secret Key!"
Action: Type your Secret Key
```

### 2️⃣ Too Short
```
❌ Error: "Secret Key is too short. Minimum 3 characters required."
Action: Add more characters
```

### 3️⃣ Too Long
```
❌ Error: "Secret Key is too long. Maximum 50 characters allowed."
Action: Remove extra characters
```

### 4️⃣ Invalid Characters
```
❌ Error: "Invalid characters in Secret Key. Use only letters, numbers, hyphens, and underscores."
Action: Remove special characters like @#$%
```

### 5️⃣ Not in Database
```
❌ Error: "Invalid Secret Key - Complaint not found in database"
Action: Check your Secret Key spelling
```

---

## How to Use

### Step 1: Visit Page
```
Go to: http://yoursite/track
```

### Step 2: Enter Secret Key
```
Input box shows: "Enter Secret Key (e.g. CYB-X2A1)"
Enter your key or paste it
```

### Step 3: Click TRACK
```
Click TRACK button or press Enter
System validates and searches database
```

### Step 4: View Status
```
✅ If found:
   See timeline with current status
   
❌ If not found:
   Get error message
   Check your Secret Key
```

---

## Key Features

| Feature | Status |
|---------|--------|
| Empty input check | ✅ Active |
| Length validation | ✅ Active (3-50) |
| Format validation | ✅ Active |
| Database lookup | ✅ Active |
| Real status display | ✅ Active |
| Error messages | ✅ Active |
| Enter key support | ✅ Active |
| Input limit | ✅ maxlength=50 |

---

## Common Issues

### Issue 1: "I entered a valid key but got 'Not Found' error"
**Solution**: 
- Double-check spelling
- Verify key matches case (if case-sensitive)
- Try without spaces at start/end
- Contact support if sure it's correct

### Issue 2: "The page accepted my input but showed random status"
**Solution**: 
- This issue is FIXED
- Page now shows real status from database
- If seeing old behavior, refresh page (Ctrl+F5)

### Issue 3: "Can't paste long strings into the box"
**Solution**: 
- Field limited to 50 characters maximum
- This is for security
- Try copying a shorter portion of your key

### Issue 4: "Getting 'Invalid characters' error"
**Solution**: 
- Allowed: Letters (a-z, A-Z), Numbers (0-9), Hyphens (-), Underscores (_)
- Remove: Spaces, @, #, $, %, &, /, \, etc.
- Example: "CYB-123" ✅ vs "CYB@123" ❌

---

## Support

If you're still having issues:

1. **Check Your Key**: Spelling, spaces, special characters
2. **Try Again**: Refresh and re-enter
3. **Contact Support**:
   - Email: support@cybercrime.gov.in
   - Phone: +91-XXXX-XXXX-XXXX
   - Website: www.cybersecurity.gov.in

---

## For Developers

### Frontend Files
- `frontend/templates/track.html` - Main tracking page
- Validations: JavaScript functions in `<script>` tag

### Backend Files
- `backend/app.py` - `/get_status/<ticket_id>` endpoint
- Database: `complaints` table with `ticket_id` and `status` columns

### Validation Logic
```javascript
✅ V1: Empty check
✅ V2: Length (3-50)
✅ V3: Format (regex)
✅ V4: Backend DB lookup
```

---

**Status**: ✅ WORKING PERFECTLY  
**Last Updated**: 2024  
**Version**: 2.0 (Fixed)
