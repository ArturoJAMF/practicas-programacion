/*
 * EJERCICIO 1 — Hola Mundo y estilos
 * Enunciado: Muestra una tarjeta con tu nombre, carrera y una descripción,
 * usando View, Text, Image y StyleSheet.
 * Conceptos: componentes básicos, StyleSheet, flexbox.
 */
import React from 'react';
import { View, Text, Image, StyleSheet } from 'react-native';

export default function Ejercicio01() {
  return (
    <View style={styles.contenedor}>
      <View style={styles.tarjeta}>
        <Image
          style={styles.avatar}
          source={{ uri: 'https://reactnative.dev/img/tiny_logo.png' }}
        />
        <Text style={styles.nombre}>Arturo Ferrusca</Text>
        <Text style={styles.carrera}>Ingeniería en Sistemas Computacionales</Text>
        <Text style={styles.descripcion}>¡Hola Mundo desde React Native! 🚀</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  tarjeta: { backgroundColor: '#fff', padding: 24, borderRadius: 16, alignItems: 'center', elevation: 4, width: '85%' },
  avatar: { width: 80, height: 80, marginBottom: 12 },
  nombre: { fontSize: 22, fontWeight: 'bold' },
  carrera: { fontSize: 14, color: '#666', marginVertical: 6, textAlign: 'center' },
  descripcion: { fontSize: 16, marginTop: 8 },
});
