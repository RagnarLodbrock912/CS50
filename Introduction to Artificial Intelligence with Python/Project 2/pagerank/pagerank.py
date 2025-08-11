import os
import random
import copy
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    pages = list(corpus.keys())
    N = len(pages)
    pagerank = {p: (1 - damping_factor) / N for p in pages}

    if len(corpus[page]) == 0:
        for p in pages:
            pagerank[p] += damping_factor / N
    else:
        for p in corpus[page]:
            pagerank[p] += damping_factor / len(corpus[page])

    return pagerank



def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    pages = list(corpus.keys())
    counts = {page: 0 for page in pages}

    current_page = random.choice(pages)
    counts[current_page] += 1

    for _ in range(n - 1):
        distribution = transition_model(corpus, current_page, damping_factor)
        current_page = random.choices(
            population=list(distribution.keys()),
            weights=list(distribution.values()),
            k=1
        )[0]
        counts[current_page] += 1

    pagerank = {page: counts[page] / n for page in pages}
    return pagerank


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    pages = list(corpus.keys())
    N = len(pages)

    pagerank = {page: 1 / N for page in pages}

    while True:
        new_pagerank = {}

        for page in pages:
            new_rank = (1 - damping_factor) / N
            total = 0
            for other_page in pages:
                links = corpus[other_page]
                if len(links) == 0:
                    total += pagerank[other_page] / N
                elif page in links:
                    total += pagerank[other_page] / len(links)

            new_rank += damping_factor * total
            new_pagerank[page] = new_rank

        if all(abs(new_pagerank[p] - pagerank[p]) < 0.001 for p in pages):
            return new_pagerank

        pagerank = new_pagerank




if __name__ == "__main__":
    main()
