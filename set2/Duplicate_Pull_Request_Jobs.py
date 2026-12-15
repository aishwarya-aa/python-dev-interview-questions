# Duplicate Pull Request Jobs
# The code below handles pull request events. Each repository and commit combination should be queued only once.
# Identify and fix the issue(s). Explain your reasoning and how you would verify the solution.
processed = set()
jobs = []

def enqueue(job):
    jobs.append(job)

def handle_event(repository, commit):
    if repository in processed:
        print("Duplicate event")
        return
    job = {"repository": repository, "commit": commit}
    enqueue(job)
    processed.add(repository)
    print("Job queued")

handle_event("payments-api", "commit-101")
handle_event("payments-api", "commit-101")
handle_event("payments-api", "commit-102")
print("Jobs:", jobs)


# Expected behavior: The first event should create a job, the second should be treated as a duplicate, and the third should create a new job.
