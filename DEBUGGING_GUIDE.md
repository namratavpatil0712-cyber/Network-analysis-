# Threat Intelligence - Debugging Guide

## What Changed
Added comprehensive logging to both backend and frontend to help diagnose the JSON parsing error.

### Backend Changes (app.py)
✅ Added detailed logging at each step of threat intelligence generation
✅ Each function now includes try-catch with error logging
✅ Print statements with 🔵🟢🔴 emojis for easy tracking

### Frontend Changes (threat_intelligence.html)
✅ Added data sanitization to ensure all fields are properly formatted
✅ Comprehensive console logging with timestamps
✅ Shows exact response body in error message
✅ Better error messages directing to console for details

## How to Debug

### Step 1: Open Browser Developer Console
1. Press **F12** to open Developer Tools
2. Go to **Console** tab
3. Go to **Network** tab (second tab)

### Step 2: Trigger the Error
1. Go to Pattern Analysis page
2. Click on any threat in the analysis results
3. Click **THREAT INTELLIGENCE** button

### Step 3: Check Console Output
In the **Console tab**, look for messages like:
```
🔵 Generating threat intelligence...
✅ Raw threat data from localStorage: {...}
✅ Sanitized threat data: {...}
⏳ Sending POST request to /analyze_threat_intelligence...
📤 Request payload: {...}
📊 Response status: 200
📊 Response headers: {...}
📄 Response body (first 500 chars): {...}
```

### Step 4: Check Network Response
In the **Network tab**:
1. Look for the `analyze_threat_intelligence` POST request
2. Click on it
3. Go to **Response** tab
4. See what the backend returned

### Step 5: Check Backend Logs
Look at the Flask server terminal for messages like:
```
🔵 [THREAT INTELLIGENCE] Request received
✅ [THREAT INTELLIGENCE] Received data: {...}
✅ [THREAT INTELLIGENCE] Extracted parameters: threat=..., src=..., dst=..., conf=...%
⏳ [THREAT INTELLIGENCE] Building threat overview...
✅ [THREAT INTELLIGENCE] Threat overview built
⏳ [THREAT INTELLIGENCE] Generating threat description...
...
✅ [THREAT INTELLIGENCE] Complete profile generated successfully
```

## Common Issues & Solutions

### Error: "Unexpected token '<', '<!doctype'"
**Cause**: Backend returning HTML error page instead of JSON
**Solution**: 
- Check Flask server logs for error messages
- Look for ❌ messages in the logging output
- Check if an exception is being raised in one of the helper functions

### Error: "Cannot read property 'threat_overview' of undefined"
**Cause**: JSON response doesn't have expected structure
**Solution**:
- Check network tab to see what JSON was returned
- Verify all fields are being populated
- Check backend logs for partial generation errors

### Error: "Failed to fetch" or no response
**Cause**: Server error or endpoint not found
**Solution**:
- Check Flask server is running on http://127.0.0.1:8080
- Check endpoint URL is correct: `/analyze_threat_intelligence`
- Check CORS is enabled (it should be)

## Data Flow Diagram

```
Pattern Analysis Page
    ↓
  (User clicks threat)
    ↓
Store threatData in localStorage
    ↓
Navigate to /threat_intelligence
    ↓
Load threat_intelligence.html
    ↓
Call generateThreatIntelligence()
    ↓
Fetch threatDataStr from localStorage
    ↓
Sanitize all fields (ensure proper types)
    ↓
POST to /analyze_threat_intelligence
    ↓
Backend receives threat_data
    ↓
Extract & validate parameters
    ↓
Call helper functions:
  - map_risk_to_severity
  - generate_threat_description
  - generate_threat_indicators
  - generate_mitre_mappings
  - map_risk_to_impact
  - generate_recommended_actions
  - generate_preventive_controls
  - generate_detective_controls
  - generate_corrective_controls
  - generate_ai_summary
    ↓
Build intelligence_profile JSON
    ↓
Return jsonify(intelligence_profile)
    ↓
Frontend receives JSON
    ↓
Parse and display in dashboard
```

## Expected Sample Output

### Sample Request Payload:
```json
{
  "threat_data": {
    "detected_attack": "DDoS Attack",
    "risk_level": "High",
    "confidence_score": 80,
    "port": "443",
    "protocol": "TCP",
    "src_ip": "192.168.1.100",
    "dst_ip": "10.0.0.1",
    "traffic_status": "Suspicious",
    "timestamp": "2024-01-03T17:53:00Z"
  }
}
```

### Sample Response Structure:
```json
{
  "threat_overview": {
    "threat_name": "DDoS Attack",
    "threat_category": "Network Attack",
    "confidence_score": 80,
    "detection_timestamp": "2024-01-03T17:53:00Z",
    "source_ip": "192.168.1.100",
    "destination_ip": "10.0.0.1",
    "target_port": "443",
    "protocol": "TCP",
    "severity_level": "High"
  },
  "threat_description": "Distributed Denial of Service attack...",
  "threat_indicators": [...],
  "mitre_att_and_ck": [...],
  "risk_assessment": {...},
  "threat_intelligence_score": 80,
  "recommended_actions": [...],
  "security_controls": {...},
  "ai_summary": "AI Analysis: Volumetric attack detected..."
}
```

## Next Steps
1. Take a screenshot of the console output showing the error
2. Check the network tab response
3. Look at Flask server terminal output
4. Share the logs with the development team

All the debugging info needed is now in the console - this should help identify the exact cause quickly!
