/*
 * EJERCICIO 2 — Contador
 * Enunciado: Crea un contador con botones +, − y reiniciar. No debe bajar de 0.
 * Conceptos: useState, eventos onPress, actualización funcional del estado.
 */
import React, { useState } from 'react';
import { View, Text, Button, StyleSheet } from 'react-native';

export default function Ejercicio02() {
  const [cuenta, setCuenta] = useState(0);

  return (
    <View style={styles.contenedor}>
      <Text style={styles.numero}>{cuenta}</Text>
      <View style={styles.fila}>
        <Button title="−" onPress={() => setCuenta((c) => Math.max(0, c - 1))} />
        <Button title="Reiniciar" color="#d9534f" onPress={() => setCuenta(0)} />
        <Button title="+" onPress={() => setCuenta((c) => c + 1)} />
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  numero: { fontSize: 72, fontWeight: 'bold', marginBottom: 24 },
  fila: { flexDirection: 'row', gap: 16 },
});
