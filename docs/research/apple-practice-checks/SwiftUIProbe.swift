import SwiftUI

struct SwiftUIProbe: View {
    let title: String
    var body: some View {
        NavigationStack {
            Text(title)
                .foregroundStyle(.primary)
                .clipShape(.rect(cornerRadius: 8))
        }
    }
}

struct LegacyAPIProbe: View {
    var body: some View {
        NavigationView {
            Text("Tap").foregroundColor(.red).cornerRadius(8)
                .onTapGesture {}
        }
    }
}
