import 'package:flutter/material.dart';
import 'birth_details_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Astrology AI"), centerTitle: true),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            Navigator.push(
              context,
              MaterialPageRoute(
                builder: (context) => const BirthDetailsScreen(),
              ),
            );
          },
          child: const Text("New Horoscope"),
        ),
      ),
    );
  }
}
