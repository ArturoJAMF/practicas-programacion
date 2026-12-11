/*
 * EJERCICIO 8 — Conversor de temperatura
 * Enunciado: Convierte entre °C y °F con un botón para invertir la dirección.
 * Conceptos: estado derivado, parseFloat, teclado numérico.
 */
import React, { useState } from 'react';
import { View, Text, TextInput, Button, StyleSheet } from 'react-native';

export default function Ejercicio08() {
  const [valor, setValor] = useState('');
  const [aFahrenheit, setAFahrenheit] = useState(true);

  const numero = parseFloat(valor.replace(',', '.'));
  const resultado = isNaN(numero)
    ? ''
    : aFahrenheit
    ? (numero * 9) / 5 + 32
    : ((numero - 32) * 5) / 9;

  return (
    <View style={styles.contenedor}>
      <Text style={styles.etiqueta}>{aFahrenheit ? 'Celsius → Fahrenheit' : 'Fahrenheit → Celsius'}</Text>
      <TextInput
        style={styles.input}
        keyboardType="numeric"
        placeholder={aFahrenheit ? '°C' : '°F'}
        value={valor}
        onChangeText={setValor}
      />
      <Text style={styles.resultado}>
        {resultado === '' ? '—' : `${resultado.toFixed(2)} ${aFahrenheit ? '°F' : '°C'}`}
      </Text>
      <Button title="Invertir conversión" onPress={() => setAFahrenheit((v) => !v)} />
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, justifyContent: 'center', padding: 24, gap: 16 },
  etiqueta: { fontSize: 18, fontWeight: '600', textAlign: 'center' },
  input: { backgroundColor: '#fff', borderRadius: 8, padding: 12, fontSize: 20, textAlign: 'center' },
  resultado: { fontSize: 32, textAlign: 'center', fontWeight: 'bold' },
});
