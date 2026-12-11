/*
 * EJERCICIO 6 — Temporizador / cronómetro
 * Enunciado: Crea un cronómetro con iniciar, pausar y reiniciar.
 * Conceptos: useEffect con limpieza (clearInterval), dependencias.
 */
import React, { useState, useEffect } from 'react';
import { View, Text, Button, StyleSheet } from 'react-native';

const formatear = (s) => {
  const m = String(Math.floor(s / 60)).padStart(2, '0');
  const seg = String(s % 60).padStart(2, '0');
  return `${m}:${seg}`;
};

export default function Ejercicio06() {
  const [segundos, setSegundos] = useState(0);
  const [activo, setActivo] = useState(false);

  useEffect(() => {
    if (!activo) return;
    const id = setInterval(() => setSegundos((s) => s + 1), 1000);
    return () => clearInterval(id); // limpieza al pausar o desmontar
  }, [activo]);

  return (
    <View style={styles.contenedor}>
      <Text style={styles.tiempo}>{formatear(segundos)}</Text>
      <View style={styles.fila}>
        <Button title={activo ? 'Pausar' : 'Iniciar'} onPress={() => setActivo((a) => !a)} />
        <Button title="Reiniciar" color="#d9534f" onPress={() => { setActivo(false); setSegundos(0); }} />
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  tiempo: { fontSize: 64, fontVariant: ['tabular-nums'], marginBottom: 24 },
  fila: { flexDirection: 'row', gap: 16 },
});
