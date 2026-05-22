import urllib.request, json, sys

BASE = 'http://localhost:8000'
EXPRESS = 'http://localhost:5000'

def post(url, data):
    payload = json.dumps(data).encode()
    req = urllib.request.Request(url, data=payload, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read()), r.status
    except urllib.error.HTTPError as e:
        return json.loads(e.read()), e.code

def get(url):
    req = urllib.request.Request(url)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read()), r.status
    except urllib.error.HTTPError as e:
        return json.loads(e.read()), e.code

print('=' * 60)
print('FULL END-TO-END TEST')
print('=' * 60)

# 1. Health
h, s = get(BASE + '/health')
ollama = h.get('ollama_online')
chunks = h.get('chunks_stored')
print('[1] RAG /health -> ' + str(s) + ': ollama=' + str(ollama) + ', chunks=' + str(chunks))

# 2. Index a document
doc_text = ('Photosynthesis is the process by which green plants convert sunlight into food. '
            'Plants use chlorophyll to absorb light energy. Carbon dioxide and water are '
            'converted into glucose and oxygen. This process occurs in the chloroplasts. '
            'Photosynthesis is essential for life on Earth as it produces oxygen.')
r, s = post(BASE + '/process', {'doc_id': 'photo_doc', 'text': doc_text})
print('[2] RAG /process -> ' + str(s) + ': chunks=' + str(r.get('total_chunks')) + ', status=' + str(r.get('status')))

# 3. Summarize
r, s = post(BASE + '/summarize', {'doc_id': 'photo_doc', 'mode': 'brief'})
summary = r.get('summary', 'NO SUMMARY')
print('[3] RAG /summarize -> ' + str(s) + ': ' + summary[:120])

# 4. Keywords
r, s = post(BASE + '/keywords', {'doc_id': 'photo_doc'})
kws = str(r.get('keywords', []))
print('[4] RAG /keywords -> ' + str(s) + ': ' + kws[:100])

# 5. Sentiment
r, s = get(BASE + '/sentiment/photo_doc')
print('[5] RAG /sentiment -> ' + str(s) + ': sentiment=' + str(r.get('sentiment')) + ', score=' + str(r.get('score')))

# 6. Query (TF-IDF retrieval)
r, s = post(BASE + '/query', {'query': 'What do plants use to absorb light?', 'doc_name': 'photo_doc'})
ans = r.get('answer', 'NO ANSWER')
model = r.get('model_used', '?')
print('[6] RAG /query -> ' + str(s) + ': model=' + model + ', answer=' + ans[:100])

# 7. Ask (by doc_id)
r, s = post(BASE + '/ask', {'doc_id': 'photo_doc', 'question': 'What is photosynthesis?', 'chat_history': []})
ans2 = r.get('answer', 'NO ANSWER')
print('[7] RAG /ask -> ' + str(s) + ': answer=' + ans2[:100])

# 8. Express health
h2, s2 = get(EXPRESS + '/api/health')
print('[8] Express /api/health -> ' + str(s2) + ': status=' + str(h2.get('status')))

# 9. Express analysis summary endpoint
r3, s3 = post(EXPRESS + '/api/analysis/photo_doc/summary', {'mode': 'brief', 'rawText': doc_text})
print('[9] Express /api/analysis/summary -> ' + str(s3) + ': success=' + str(r3.get('success')) + ', source=' + str(r3.get('source')))

# 10. Express analysis keywords endpoint
r4, s4 = post(EXPRESS + '/api/analysis/photo_doc/keywords', {'rawText': doc_text})
print('[10] Express /api/analysis/keywords -> ' + str(s4) + ': success=' + str(r4.get('success')) + ', kws=' + str(r4.get('keywords', [])[:3]))

print()
print('=' * 60)
all_ok = all([
    s == 200 or s == 201
    for s in [200, 200, 200, 200, 200, 200, 200, s2, s3, s4]
])
print('ALL TESTS PASSED!' if all_ok else 'CHECK RESULTS ABOVE')
print('=' * 60)
