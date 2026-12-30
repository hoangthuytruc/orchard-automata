import ApplePracticeChecks
import Testing
import XCTest

@Test(arguments: [0, 1, 100])
func actorCountMatchesTasks(_ n: Int) async {
    #expect(await countConcurrently(n) == n)
}

@Test
func requireUnwrapsExpectedValue() throws {
    let values: [Int] = [42]
    let first = try #require(values.first)
    #expect(first == 42)
}

final class XCTestAsyncChecks: XCTestCase {
    func testAsyncFulfillment() async {
        let done = expectation(description: "callback")
        Task {
            done.fulfill()
        }
        await fulfillment(of: [done], timeout: 2)
    }
}
