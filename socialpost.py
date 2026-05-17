#!/usr/bin/env python3
"""
SocialPost Generator - CLI tool to convert long-form content into
optimized posts for Twitter/X, LinkedIn, Reddit, and Threads.

Usage:
  python socialpost.py input.txt --platform twitter
  python socialpost.py input.txt --platform linkedin
  python socialpost.py input.txt --platform all

Sellable as a premium Python CLI tool for content creators.
"""
import argparse, os, re, json, textwrap
from datetime import datetime

def read_content(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()

def extract_title(content):
    lines = content.split("\n")
    for line in lines[:5]:
        if line.startswith("Title:"):
            return line.replace("Title:", "").strip()
    return "Untitled"

def extract_key_points(content, max_points=5):
    """Extract bullet points and key takeaways"""
    points = []
    for line in content.split("\n"):
        line = line.strip()
        if line.startswith("- ") or line.startswith("* "):
            points.append(line[2:])
        if len(points) >= max_points:
            break
    return points

def twitter_thread(content):
    """Convert content to Twitter thread"""
    title = extract_title(content)
    intro_para = ""
    paras = [p for p in content.split("\n\n") if len(p.strip()) > 50]
    if paras:
        intro_para = paras[0][:200]
    
    thread = []
    # Tweet 1: Hook
    thread.append(f"🧵 {title}\n\n{intro_para[:180]}...\n\n👇 Let me break this down:")
    
    # Middle tweets: key points
    points = extract_key_points(content)
    for i, point in enumerate(points[:4], 1):
        tweet = f"{i}. {point[:240]}"
        thread.append(tweet)
    
    # Last tweet: CTA
    thread.append(f"💡 Want the full guide? Save this thread and follow for more!\n\n#Python #Automation #DevTools")
    
    return thread

def linkedin_post(content):
    """Convert content to LinkedIn post"""
    title = extract_title(content)
    lines = content.split("\n")
    
    # Get first meaningful paragraph
    intro = ""
    for p in content.split("\n\n"):
        if len(p.strip()) > 100 and not p.startswith("Title:"):
            intro = p[:300]
            break
    
    post = f"""**{title}**

{intro}...

**Key Takeaways:**
"""
    points = extract_key_points(content, 4)
    for p in points:
        post += f"\n• {p}"
    
    post += f"\n\n---\n\n💬 What's your experience with this? Comment below!\n👍 Follow for more Python & automation tips.\n\n#Python #Automation #DataEngineering #Programming"
    
    return post

def reddit_post(content):
    """Convert content to Reddit post"""
    title = extract_title(content)
    
    intro = ""
    for p in content.split("\n\n"):
        if len(p.strip()) > 80 and not p.startswith("Title:"):
            intro = p[:400]
            break
    
    post = f"""**{title}**

{intro}

**What I built:** A Python tool that automates this entire process.

Let me know if you have questions or want me to share the code!

---
*Posted with {datetime.now().strftime('%B %Y')} - happy to answer questions*
"""
    return post

def main():
    parser = argparse.ArgumentParser(description="SocialPost Generator - Convert long-form content to social media posts")
    parser.add_argument("input", help="Path to input content file (.txt or .md)")
    parser.add_argument("--platform", "-p", choices=["twitter", "linkedin", "reddit", "threads", "all"], 
                        default="all", help="Target platform")
    parser.add_argument("--output", "-o", help="Output file (prints to console if omitted)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"Error: File '{args.input}' not found")
        return 1
    
    content = read_content(args.input)
    
    results = {}
    
    if args.platform in ("twitter", "all"):
        results["twitter"] = twitter_thread(content)
    if args.platform in ("linkedin", "all"):
        results["linkedin"] = linkedin_post(content)
    if args.platform in ("reddit", "all"):
        results["reddit"] = reddit_post(content)
    if args.platform in ("threads", "all"):
        results["threads"] = twitter_thread(content)  # Threads similar format
    
    output = f"""# SocialPost Generator Output
# Generated: {datetime.now().isoformat()}
# Source: {args.input}
# Platform: {args.platform}
# ========================================

"""
    for platform, content_data in results.items():
        output += f"\n## {platform.upper()} POST\n" + "="*50 + "\n"
        if isinstance(content_data, list):
            for i, tweet in enumerate(content_data, 1):
                output += f"\nTweet {i}/{len(content_data)}:\n{'-'*30}\n{tweet}\n"
                if i < len(content_data):
                    output += "\n[Next tweet →]\n"
        else:
            output += f"\n{content_data}\n"
        output += "\n" + "="*50 + "\n"
    
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"✅ Saved to {args.output}")
    else:
        print(output)
    
    # Track usage for analytics
    print(f"\n📊 Stats: {len(results)} posts generated from {os.path.basename(args.input)}")
    
    return 0

if __name__ == "__main__":
    exit(main())
