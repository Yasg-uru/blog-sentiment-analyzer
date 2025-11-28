import requests
from bs4 import BeautifulSoup

def fetch_blog_text(url):
	"""
	Fetches and extracts main text content from a blog URL.
	Returns plain text or None if failed.
	"""
	try:
		resp = requests.get(url, timeout=10)
		resp.raise_for_status()
	except Exception:
		return None
	soup = BeautifulSoup(resp.text, "html.parser")
	# Try to get main content
	article = soup.find('article')
	if article:
		text = article.get_text(separator=' ', strip=True)
	else:
		# Fallback: get all paragraphs
		paragraphs = soup.find_all('p')
		text = ' '.join(p.get_text(strip=True) for p in paragraphs)
	return text if text else None
