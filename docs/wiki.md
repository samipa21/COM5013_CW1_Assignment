# Design
- Items are stored once and referenced by a hash map (by ID) and a sorted list (by title).
- Due dates go into a min-heap. Old entries are ignored when the overdue report meets them.
- Each item has its own reservation queue.

# Testing
| Area | Example | Expected |
|---|---|---|
| Empty | dequeue an empty queue | nothing returned |
| Zero | key 0, value 0 | stored and found |
| Invalid | duplicate ID | error, nothing added |
| Boundary | overdue on the due date | not overdue |
| Scale | 1,000,000 items | all loaded and searchable |
| Large values | ID of 2**100 | stored and sorted correctly |
