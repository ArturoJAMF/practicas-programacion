/*
 * EJERCICIO 10 — Calculadora básica
 * Enunciado: Implementa una calculadora con + − × ÷, punto decimal y limpiar.
 * Conceptos: lógica de estado, componentes reutilizables, grid con flexbox.
 */
import React, { useState } from 'react';
import { View, Text, TouchableOpacity, StyleSheet } from 'react-native';

const FILAS = [
  ['7', '8', '9', '÷'],
  ['4', '5', '6', '×'],
  ['1', '2', '3', '−'],
  ['0', '.', '=', '+'],
];
const OPERADORES = ['+', '−', '×', '÷'];

const calcular = (a, b, op) => {
  switch (op) {
    case '+': return a + b;
    case '−': return a - b;
    case '×': return a * b;
    case '÷': return b === 0 ? NaN : a / b;
    default: return b;
  }
};

export default function Ejercicio10() {
  const [pantalla, setPantalla] = useState('0');
  const [anterior, setAnterior] = useState(null);
  const [operador, setOperador] = useState(null);
  const [nuevo, setNuevo] = useState(true);

  const presionar = (t) => {
    if (OPERADORES.includes(t)) {
      if (operador && !nuevo) {
        const r = calcular(anterior, parseFloat(pantalla), operador);
        setPantalla(String(r));
        setAnterior(r);
      } else {
        setAnterior(parseFloat(pantalla));
      }
      setOperador(t);
      setNuevo(true);
    } else if (t === '=') {
      if (operador === null) return;
      const r = calcular(anterior, parseFloat(pantalla), operador);
      setPantalla(isNaN(r) ? 'Error' : String(Number(r.toFixed(10))));
      setAnterior(null);
      setOperador(null);
      setNuevo(true);
    } else if (t === '.') {
      if (nuevo) { setPantalla('0.'); setNuevo(false); }
      else if (!pantalla.includes('.')) setPantalla(pantalla + '.');
    } else {
      setPantalla(nuevo || pantalla === '0' ? t : pantalla + t);
      setNuevo(false);
    }
  };

  const limpiar = () => { setPantalla('0'); setAnterior(null); setOperador(null); setNuevo(true); };

  return (
    <View style={styles.contenedor}>
      <Text style={styles.pantalla} numberOfLines={1} adjustsFontSizeToFit>{pantalla}</Text>
      <TouchableOpacity style={[styles.tecla, styles.limpiar]} onPress={limpiar}>
        <Text style={styles.teclaTexto}>C</Text>
      </TouchableOpacity>
      {FILAS.map((fila, i) => (
        <View key={i} style={styles.fila}>
          {fila.map((t) => (
            <TouchableOpacity
              key={t}
              style={[styles.tecla, (OPERADORES.includes(t) || t === '=') && styles.operador]}
              onPress={() => presionar(t)}
            >
              <Text style={styles.teclaTexto}>{t}</Text>
            </TouchableOpacity>
          ))}
        </View>
      ))}
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, padding: 12, justifyContent: 'flex-end' },
  pantalla: { fontSize: 56, textAlign: 'right', padding: 16, backgroundColor: '#fff', borderRadius: 8, marginBottom: 8 },
  fila: { flexDirection: 'row' },
  tecla: { flex: 1, margin: 4, paddingVertical: 20, backgroundColor: '#e0e0e5', borderRadius: 10, alignItems: 'center' },
  operador: { backgroundColor: '#ff9f0a' },
  limpiar: { backgroundColor: '#d9534f', flex: 0, marginBottom: 4 },
  teclaTexto: { fontSize: 24, color: '#111' },
});
