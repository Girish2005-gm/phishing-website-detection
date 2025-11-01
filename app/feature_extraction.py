import re
import urllib.parse as urlparse
import pandas as pd
import numpy as np

def extract_features(url):
    features = {}
    parsed = urlparse.urlparse(url)

    # Basic structural features
    features['NumDots'] = url.count('.')
    features['SubdomainLevel'] = len(parsed.netloc.split('.')) - 2
    features['PathLevel'] = len(parsed.path.split('/')) - 1
    features['UrlLength'] = len(url)
    features['NumDash'] = url.count('-')
    features['NumDashInHostname'] = parsed.netloc.count('-')
    features['AtSymbol'] = 1 if '@' in url else 0
    features['TildeSymbol'] = 1 if '~' in url else 0
    features['NumUnderscore'] = url.count('_')
    features['NumPercent'] = url.count('%')
    features['NumQueryComponents'] = len(parsed.query.split('&')) if parsed.query else 0
    features['NumAmpersand'] = url.count('&')
    features['NumHash'] = url.count('#')
    features['NumNumericChars'] = len(re.findall(r'[0-9]', url))
    features['NoHttps'] = 0 if url.startswith("https") else 1
    features['RandomString'] = 0
    features['IpAddress'] = 1 if re.search(r'(\d{1,3}\.){3}\d{1,3}', url) else 0
    features['DomainInSubdomains'] = 0
    features['DomainInPaths'] = 0
    features['HttpsInHostname'] = 1 if "https" in parsed.netloc else 0
    features['HostnameLength'] = len(parsed.netloc)
    features['PathLength'] = len(parsed.path)
    features['QueryLength'] = len(parsed.query)
    features['DoubleSlashInPath'] = 1 if '//' in parsed.path else 0
    features['NumSensitiveWords'] = len(re.findall(r'login|secure|account|update', url.lower()))
    features['EmbeddedBrandName'] = 0

    # External ratio-based / HTML-related placeholders
    features['PctExtHyperlinks'] = 0
    features['PctExtResourceUrls'] = 0
    features['ExtFavicon'] = 0
    features['InsecureForms'] = 0
    features['RelativeFormAction'] = 0
    features['ExtFormAction'] = 0
    features['AbnormalFormAction'] = 0
    features['PctNullSelfRedirectHyperlinks'] = 0
    features['FrequentDomainNameMismatch'] = 0
    features['FakeLinkInStatusBar'] = 0
    features['RightClickDisabled'] = 0
    features['PopUpWindow'] = 0
    features['SubmitInfoToEmail'] = 0
    features['IframeOrFrame'] = 0
    features['MissingTitle'] = 0
    features['ImagesOnlyInForm'] = 0

    # Runtime Ratio features (RT suffix)
    features['SubdomainLevelRT'] = 0
    features['UrlLengthRT'] = 0
    features['PctExtResourceUrlsRT'] = 0
    features['AbnormalExtFormActionR'] = 0
    features['ExtMetaScriptLinkRT'] = 0
    features['PctExtNullSelfRedirectHyperlinksRT'] = 0

    return features


# Test it manually
if __name__ == "__main__":
    url = "https://www.google.com/search?q=openai"
    feats = extract_features(url)
    print(f"Extracted {len(feats)} features:")
    print(list(feats.keys()))
    df = pd.DataFrame([feats])
    print("\nDataFrame shape:", df.shape)
