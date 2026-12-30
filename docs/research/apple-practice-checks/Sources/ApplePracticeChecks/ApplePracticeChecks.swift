public actor Counter {
    private var value = 0

    public init() {}

    public func increment() { value += 1 }
    public func count() -> Int { value }
}

public func countConcurrently(_ n: Int) async -> Int {
    let counter = Counter()
    await withTaskGroup(of: Void.self) { group in
        for _ in 0..<n {
            group.addTask { await counter.increment() }
        }
    }
    return await counter.count()
}
