import 'package:dio/dio.dart';

class PlaceService {
  final Dio _dio = Dio();

  Future<List<dynamic>> searchPlaces(String query) async {
    try {
      final response = await _dio.get(
        "https://nominatim.openstreetmap.org/search",
        queryParameters: {
          "q": query,
          "format": "jsonv2",
          "addressdetails": 1,
          "limit": 10,
          "countrycodes": "in",
        },
        options: Options(headers: {"User-Agent": "AstrologyAI/1.0"}),
      );

      print(response.statusCode);
      print(response.data);

      return response.data;
    } catch (e) {
      print("ERROR: $e");
      return [];
    }
  }
}
