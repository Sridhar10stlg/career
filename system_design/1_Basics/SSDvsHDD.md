# SSD vs HDD

## How They Store Data

**HDD (Hard Disk Drive)**
- Mechanical storage: spinning magnetic platters + a moving read/write head (like a tiny record player).
- Data is read/written by physically moving the head to the right spot on the spinning platter.
- This physical movement (seek time + rotational delay) is the main source of latency.

**SSD (Solid State Drive)**
- No moving parts: data is stored electronically in flash memory cells (NAND).
- Any cell can be accessed almost instantly, since there's no arm to move or platter to spin.
- This is why SSDs are dramatically faster, especially for random access.

---

## Performance

| | HDD | SSD |
|---|---|---|
| Sequential read/write | ~100–200 MB/s | ~500 MB/s (SATA) to several GB/s (NVMe) |
| Random access | Slow (seek + rotation delay, ms range) | Very fast (microseconds) |
| Latency | High, variable | Low, consistent |
| IOPS (ops/sec) | Hundreds | Tens of thousands to millions |

Random access is where the gap is biggest — HDDs are fine for large sequential reads (e.g., streaming a big file) but fall apart with lots of small, scattered reads/writes (e.g., a database with random lookups).

---

## Cost & Durability

- **Cost per GB**: HDDs are cheaper per gigabyte, which is why they're still common for bulk/cold storage.
- **Durability**: SSDs have no moving parts, so they're more resistant to physical shock (drops, vibration). HDDs can suffer head crashes or mechanical wear.
- **Lifespan**: SSDs wear out based on write cycles (NAND cells degrade after many writes); HDDs wear out based on mechanical use. For typical workloads, both last years, but SSDs handle heavy random I/O much better without performance degradation over time.
- **Power**: SSDs draw less power (no motor/spinning parts), which matters for laptops and large server fleets.

---

## Why This Matters in System Design

- **Databases**: SSDs are strongly preferred when workloads involve lots of random reads/writes (e.g., OLTP databases, indexes). The high IOPS and low latency directly translate to lower query latency.
- **Caching layers**: SSDs are often used as a fast tier between RAM and HDD-backed storage (e.g., a "warm" cache tier).
- **Cold/archival storage**: HDDs (or even tape) remain cost-effective for data that's rarely accessed and doesn't need low latency — e.g., backups, logs, infrequently-read large objects.
- **Cost-performance tradeoff**: Large-scale systems often tier storage — SSDs for hot/active data, HDDs for cold/bulk data — to balance cost against performance.
- **Cloud storage classes** (e.g., S3 Standard vs Glacier, EBS gp3 vs st1) mirror this same SSD/HDD tradeoff under the hood.

---

## Data Structure Analogy: Array vs Linked List

It's tempting to map HDD → linked list and SSD → array (since SSD "feels" more random-access friendly), but the more accurate mapping is the opposite — with an important nuance about *where* the linked-list behavior actually shows up.

**SSD ≈ Array**
- NAND flash has a translation layer that maps any logical address directly to a physical cell in roughly constant time.
- No traversal needed, no penalty for "jumping around" — exactly the array property: O(1) access to any index regardless of location.

**HDD ≈ locality-dependent, not really a linked list**
- The mechanical head must physically travel to the right track. Sequential blocks are cheap to read (like scanning an array), but random blocks cost more because of seek time + rotational delay.
- The penalty is *distance-based*, not pointer-based — so it's not a true linked list either, just something that punishes scattered access the way a linked list traversal would.

**Where the linked-list comparison is literally true: the filesystem, not the drive**
- The old **FAT** filesystem (FAT12/16/32) stored each file as a literal linked list of clusters — every cluster's entry in the File Allocation Table points to the next one. Reading a file means following that chain.
- If clusters get scattered across the disk (fragmentation), the HDD head has to jump around the platter to follow the chain — genuine pointer-chasing with a seek penalty attached. This is exactly why disk defragmentation existed: rewriting files so their clusters sit contiguously (array-like) restores fast sequential reads.
- SSDs barely care about fragmentation, since random access is already near-uniform cost.
- Modern filesystems (ext4, NTFS) mostly use **indexed allocation** (inode-style block pointers / extents — closer to an array of pointers) instead of pure linked allocation, specifically to avoid the FAT chain-traversal cost.

```text
Raw device access pattern:
  SSD → array-like  (uniform O(1) addressing)
  HDD → distance/locality-dependent (not pointer-based)

Filesystem layer (historical):
  FAT       → literal linked list of clusters (fragmentation = pointer-chasing penalty)
  ext/NTFS  → indexed/array-like block pointers (inodes, extents)
```

---

## Summary

```text
HDD = mechanical, cheaper per GB, slower (especially random I/O), good for cold/bulk storage
SSD = electronic, more expensive per GB, much faster and more consistent, good for hot/active data
```