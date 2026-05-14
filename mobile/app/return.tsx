import { View, Text, StyleSheet } from 'react-native';

// TODO Phase 2: Full return flow
// Step 1: Select retailer
// Step 2: Verify return eligibility
// Step 3: Generate QR code
// Step 4: Wait for driver

export default function ReturnScreen() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>New Return</Text>
      <Text style={styles.placeholder}>Return flow — coming in Phase 2</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, alignItems: 'center', justifyContent: 'center', padding: 24 },
  title: { fontSize: 24, fontWeight: '600', marginBottom: 12 },
  placeholder: { color: '#888' },
});
